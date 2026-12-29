
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

df = pd.read_csv("Influencer_Campaign.csv")

df["Post_Date"] = pd.to_datetime(df["Post_Date"])

# 1. Calculate engagement rate
df["Engagement_Rate"] = (
    (df["Likes"] + df["Comments"] + df["Shares"])
    / (df["Followers_K"] * 1000)
) * 100

print("Engagement Rate:")
print(df[["Post_ID", "Platform", "Engagement_Rate"]])

# Dot plot sorted by engagement rate
sorted_df = df.sort_values("Engagement_Rate")

plt.figure(figsize=(9, 5))
sns.scatterplot(
    data=sorted_df,
    x="Engagement_Rate",
    y="Post_ID",
    hue="Platform",
    s=120
)
plt.title("Engagement Rate by Post")
plt.xlabel("Engagement Rate (%)")
plt.ylabel("Post ID")
plt.grid(True)
plt.tight_layout()
plt.show()

# 2. Convert interactions into percentages by platform
platform_data = df.groupby("Platform")[
    ["Likes", "Comments", "Shares"]
].sum()

platform_percent = platform_data.div(
    platform_data.sum(axis=1), axis=0
) * 100

print("\nInteraction Percentages by Platform:")
print(platform_percent.round(2))

platform_percent.plot(
    kind="bar",
    stacked=True,
    figsize=(9, 5),
    colormap="Set2"
)

plt.title("100% Stacked Interaction Chart by Platform")
plt.xlabel("Platform")
plt.ylabel("Interaction Percentage (%)")
plt.legend(title="Interaction Type")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# 3. Bubble chart
fig = px.scatter(
    df,
    x="Followers_K",
    y="Likes",
    size="Shares",
    color="Platform",
    hover_name="Post_ID",
    log_x=True,
    title="Influencer Followers vs Likes",
    labels={
        "Followers_K": "Followers (Thousands)",
        "Likes": "Number of Likes",
        "Shares": "Number of Shares"
    }
)

fig.show()

# Additional summary
print("\nAverage Engagement Rate by Content Type:")
print(
    df.groupby("Content_Type")["Engagement_Rate"]
    .mean()
    .sort_values(ascending=False)
)
