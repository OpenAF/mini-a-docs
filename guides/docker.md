---
layout: page
title: Run with Docker
permalink: /guides/docker/
section: Guides
section_url: /guides/
description: Use a container for a first run or a persistent Web setup.
level: Practical guide
---

## Start a container with your model configuration

Docker lets you run mini-a without installing OpenAF on the host. Configure `OAF_MODEL` in your terminal first, then pass it into the container:

```bash
docker run --rm -e OAF_MODEL -p 127.0.0.1:8080:8080 \
  openaf/mini-a onport=8080 webadvanced=true usestream=true
```

Open the authenticated URL printed by the container. The host port is bound to loopback for a local first run. The container must be able to reach your provider; `localhost` in a model URL refers to the container itself, not your host's Ollama service.

`--rm` removes the container after it exits. Mount a dedicated directory when you want histories or output to persist, and configure Mini-a's paths to use that directory. Pin the image version or digest for reproducible deployments; the unqualified image above follows the published default tag.

For an interactive terminal, add `-it` and omit the Web startup options. See [Web authentication and storage]({{ '/guides/web/' | relative_url }}) before exposing the service to other users.


## Docker Support
{: #docker-support }

Run mini-a in a **Docker container** for full isolation, reproducible environments, and easy deployment.

### Docker Compose Example
{: #docker-compose-example }

```yaml
version: "3.8"
services:
  mini-a:
    image: openaf/mini-a
    environment:
      - OAF_MODEL="(type: openai, model: gpt-5.2, key: '...')"
      - OAF_LC_MODEL="(type: openai, model: gpt-5-mini, key: '...')"
    ports:
      - "8080:8080"
    volumes:
      - ./workspace:/workspace
    command: onport=8080
```

Docker containers provide a natural sandbox for shell execution — you can enable `useshell=true` inside the container without exposing your host system.
