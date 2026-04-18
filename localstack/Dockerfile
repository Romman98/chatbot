FROM localstack/localstack

COPY initializer.sh /etc/localstack/init/ready.d/initializer.sh
COPY sales.csv /opt/code/localstack/sales.csv
RUN chmod +x /etc/localstack/init/ready.d/initializer.sh

ENV AWS_ACCESS_KEY_ID=test
ENV AWS_SECRET_ACCESS_KEY=test
ENV AWS_DEFAULT_REGION=us-east-1
