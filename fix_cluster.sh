#!/bin/bash
for container in namenode nodemanager; do
  docker exec -u root $container bash -c 'echo "deb http://archive.debian.org/debian stretch main" > /etc/apt/sources.list'
  docker exec -u root $container bash -c 'echo "deb http://archive.debian.org/debian-security stretch/updates main" >> /etc/apt/sources.list'
  docker exec -u root $container apt-get -o Acquire::Check-Valid-Until=false update
  docker exec -u root $container apt-get install -y python3
done

bash run_hadoop_job.sh
