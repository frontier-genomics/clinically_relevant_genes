#################################################################################
# STAGE - BUILD
#################################################################################
FROM python:3.11-slim as build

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
FROM build as tests
RUN python -m pip install --no-cache-dir --disable-pip-version-check -r requirements-dev.txt

#################################################################################
# STAGE - RUNTIME
#################################################################################
FROM python:3.11-slim AS runtime
WORKDIR /app
COPY --from=build /app /app
COPY --from=build /usr/local/lib/python3.11/ /usr/local/lib/python3.11/
CMD ["./docker-entrypoint.sh"]