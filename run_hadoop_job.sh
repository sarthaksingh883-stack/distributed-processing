#!/bin/bash
docker compose up -d
sleep 45

docker exec namenode hdfs dfs -mkdir -p /input
docker exec namenode hdfs dfs -put -f /data/logs.txt /input/
docker exec namenode hdfs dfs -rm -r -f /output

docker exec namenode chmod +x /data/mapper.py
docker exec namenode chmod +x /data/reducer.py

docker exec -w /data namenode hadoop jar /opt/hadoop-3.2.1/share/hadoop/tools/lib/hadoop-streaming-3.2.1.jar \
  -files mapper.py,reducer.py \
  -mapper mapper.py \
  -reducer reducer.py \
  -input /input/logs.txt \
  -output /output

docker exec namenode hdfs dfs -cat /output/part-00000 > hadoop_results.txt

python3 plot_results.py
