import matplotlib.pyplot as plt
import seaborn as sns

endpoints = []
counts = []

with open("hadoop_results.txt", "r") as f:
    for line in f:
        line = line.strip()
        if line.startswith("ENDPOINT:"):
            parts = line.split('\t')
            endpoints.append(parts[0].replace("ENDPOINT:", ""))
            counts.append(int(parts[1]))

# Sort and get top 5
data = list(zip(endpoints, counts))
data.sort(key=lambda x: x[1], reverse=True)
top_5 = data[:5]

labels = [x[0] for x in top_5]
values = [x[1] for x in top_5]

sns.set_theme(style="darkgrid")
plt.figure(figsize=(10, 6))
sns.barplot(x=labels, y=values, hue=labels, palette="viridis", legend=False)
plt.title("Top 5 Most Requested Endpoints (Hadoop MapReduce)")
plt.ylabel("Number of Requests")
plt.xlabel("Endpoint")

plt.tight_layout()
output_path = "/Users/sarthak/Desktop/mapreduce_graph.png"
plt.savefig(output_path)
print("Saved graph to {}".format(output_path))
