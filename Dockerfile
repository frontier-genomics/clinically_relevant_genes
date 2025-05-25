#################################################################################
# STAGE - BUILD
#################################################################################
FROM python:3.12-slim AS build

RUN apt-get update && apt-get install -y wget build-essential

# Keeps Python from generating .pyc files in the container
ENV PYTHONDONTWRITEBYTECODE=1
# Turns off buffering for easier container logging
ENV PYTHONUNBUFFERED=1

WORKDIR /app
COPY requirements.txt .
RUN python -m pip install --no-cache-dir --disable-pip-version-check -r requirements.txt
COPY . /app

#################################################################################
# STAGE - TESTS
#################################################################################
FROM build AS tests
RUN python -m pip install --no-cache-dir --disable-pip-version-check -r requirements-dev.txt
ENV PYTHONPATH=src

#################################################################################
# STAGE - RUNTIME
#################################################################################
FROM python:3.12-slim AS runtime
ENV PYTHONUNBUFFERED=1
ENV PYTHONPATH=src
WORKDIR /app
COPY --from=build /app /app
COPY --from=build /usr/local /usr/local
ENTRYPOINT ["snakemake", "--cores", "1", "--verbose"]