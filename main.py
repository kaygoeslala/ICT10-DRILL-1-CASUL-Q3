from pyscript import document

def compute_average(event):
    score1 = document.getElementById("score1").value
    score2 = document.getElementById("score2").value

    if score1 == "" or score2 == "":
        document.getElementById("average").innerText = ""
        document.getElementById("result").innerText = "Please enter both scores"
        return

    score1 = float(score1)
    score2 = float(score2)

    average = (score1 + score2) / 2
    if average >= 75:
        result = "Yes"
    else:
        result = "No"

    document.getElementById("average").innerText = str(round(average, 2))
    document.getElementById("result").innerText = result





