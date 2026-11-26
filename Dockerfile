
FROM jenkins/jenkins:lts

USER root

# Встановлення Python, Git, Chromium та необхідних інструментів
RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip \
    python3-venv \
    git \
    curl \
    unzip \
    chromium \
    chromium-driver \
    && rm -rf /var/lib/apt/lists/*

# Встановлення Allure Commandline
RUN curl -L -o /tmp/allure.tgz \
    https://github.com/allure-framework/allure2/releases/download/2.34.1/allure-2.34.1.tgz \
    && tar -xzf /tmp/allure.tgz -C /opt/ \
    && ln -s /opt/allure-2.34.1/bin/allure /usr/local/bin/allure \
    && rm /tmp/allure.tgz

# Дозволяємо Jenkins використовувати встановлені інструменти
ENV PATH="/usr/local/bin:/usr/bin:${PATH}"

USER jenkins
