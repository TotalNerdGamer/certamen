import weasyprint
import time

name = input("What should the file be named? ")
teamnum = int(input("How many teams/players?(1-6) "))
while not (1 <= teamnum <= 6):
    print("That's not between 1 and 6.")
    teamnum = int(input("How many teams/players?(1-6) "))
rounds = int(input("How many rounds? "))

teamnames = []
for i in range(teamnum):
    teamnames.append(input(f"What is the name of Team {i+1}? "))
while rounds < 1:
    print("Must be more than one.")
    rounds = int(input("How many rounds? "))
boni = int(input("How many boni?"))
while boni < 0:
    print("Must be zero or more.")
    boni = int(input("How many boni?"))
with open("temp.html") as f:
    template = f.read()
replace = ""
for i in range(rounds):
    replace = replace +(f"<h2>Round {i+1}</h2>\n")
    table = "<table>\n"
    row1 = "<tr>\n<th style=\"border-width: 1px 5px\">Q</th>\n"
    for team in teamnames: 
        row1 = row1 + (f"<th colspan=\"{2+boni}\" style=\"border-width: 1px 5px 1px 1px\">{team}</th>\n")
    row1 = row1 + "</tr>\n"
    table = table + row1
    row2 = "<tr>\n<th style=\"border-width: 1px 5px\">#</th>\n"
    for team in teamnames:
        row2 = row2 + "<th style=\"padding:0px 5px;\">T</th>\n"
        for i in range(boni):
            row2 += "<th style=\"padding:0px 5px;\">B</th>\n"
        row2 += "<th style=\"padding:0px 15px; border-width: 1px 5px 1px 1px\">A</th>\n"
    row2 = row2 + "</tr>\n"
    table = table + row2
    qrows = ""
    for i in range(20):
        row = f"<tr>\n<td style=\"border-width: 1px 5px\">{i+1}</td>\n"
        for team in teamnames:
            row = row + "<td></td>\n"
            for i in range(boni):
                row = row + "<td></td>\n"
            row = row + "<td style=\"border-width: 1px 5px 1px 1px\"></td>\n"
        qrows = qrows + row
    qrows += "</tr>\n"
    table = table + qrows + "</table>"
    replace = replace + table
template = template.replace("<div></div>",replace,1)
template = template.replace("<date></date>",time.strftime("%I:%M:%S %p on %m/%d/%Y"),1)
doc = weasyprint.HTML(string=template)
doc.write_pdf(f"out/{name}.pdf")