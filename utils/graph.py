import matplotlib.pyplot as plt

def create_graph(score):

    labels = ["Match", "Gap"]
    values = [score, 1-score]

    plt.figure()

    plt.pie(values, labels=labels, autopct='%1.1f%%')

    plt.title("Resume Match Score")

    plt.savefig("static/score_chart.png")

    plt.close()