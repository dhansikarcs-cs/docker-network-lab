# Docker Network Lab

This is a small experiment about how two services find and talk to each other
inside Docker. There is an API and a client. They run in separate containers,
on the same Docker network.

The goal is not to memorize Docker words. Try the experiments, write down what
happens, and then we can work out why.

## You need

- Docker Desktop running
- Docker Compose

## Start the API

Open PowerShell in this folder and run:

```powershell
docker compose up --build -d api
docker compose ps
```

The API should be running. Compose starts only the API here; the client is
something you run when you want to try an experiment.

## First try

```powershell
docker compose run --rm client
```

Write down what the client prints. In particular, note the address it found
for `api`, and whether it got a response.

From PowerShell, try the API through the host-published port too:

```powershell
Invoke-RestMethod http://localhost:8080/health
```

Keep these results. You'll compare them with the experiments below.

## Experiments

Try one at a time. Before each one, guess what will happen. Afterward, write
down what actually happened and whether your guess was right.

### 1. Use the other API path

```powershell
docker compose run --rm client python client.py /health
```

Does the address change? Does the response path change?

### 2. Stop the API

```powershell
docker compose stop api
docker compose run --rm client
```

The client prints the address it found before it tries the request. Notice
whether finding the address and reaching the service are the same thing.
Start the API again before continuing:

```powershell
docker compose start api
```

### 3. Change what `localhost` means

```powershell
docker compose run --rm -e API_HOST=localhost client
```

The client is running inside its own container. Compare this with the first
experiment. What machine does `localhost` seem to mean here?

### 4. Change the host-side port

Open `compose.yaml`. Change the host port from `8080` to `8090`, leaving the
container port as `8000`. Recreate the API:

```powershell
docker compose up --build -d --force-recreate api
```

Try both addresses from PowerShell:

```powershell
Invoke-RestMethod http://localhost:8080/health
Invoke-RestMethod http://localhost:8090/health
```

Then run the client container again. Did changing the host-side port affect
how the client reaches the API?

When you're done, you can change the port back or leave it at `8090`.

### 5. Look at the API's logs

```powershell
docker compose logs api
```

Which requests reached the API? Can you match them to the experiments?

## Write down what you noticed

There are no trick answers. A few lines per experiment is enough:

- What did you expect?
- What happened?
- What changed when you stopped the API?
- Why did `localhost` behave differently inside the client?
- Which port did the client use, and which port did PowerShell use?

Don't worry about explaining the terms yet. The observations come first.

## Run the tests

The tests check the API response and its not-found response locally:

```powershell
python -m unittest discover -s tests -v
```

They do not need Docker or an internet connection.

## Clean up

```powershell
docker compose down
```

This removes the lab containers and network. It does not remove the built image.
