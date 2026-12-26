from pathlib import Path
import json

names = ["Selvedge", "In the Pocket", "At Your Expense", "As Of", "Says Who"]
stems = ["Selvedge", "InThePocket", "AtYourExpense", "AsOf", "SaysWho"]
bases = ["DMMono", "DMMono", "BarlowCondensed", "Lora", "IBMPlexSans"]
examples = [
    ["~counterpoint counterpoint", "~Kanav Jain", "~pattern pattern", "~level"],
    [
        "!5/16|7/16!",
        "!3/8|5/8!",
        "!5/16!",
        "!3:4!",
        "plays X..o+x--X.x.o.x.",
        "!5/8>2!",
    ],
    [
        "Opt out. Contact support.",
        "Please resubmit. Keep a copy.",
        "Check back later. Allow 30 days.",
    ],
    ["feminism@2002", "feminism@2024", "liberalism@", "anarchism@2006"],
    [
        "Our seamless, world-class service",
        "Click here to utilize it",
        "The patient failed treatment.",
    ],
]
history = json.loads(Path("history.json").read_text())
burdens = {
    "self-service": "you do the work",
    "patient responsibility": "you pay",
    "contact support": "you chase a fix",
    "automatic renewal": "silence renews",
    "opt out": "you must refuse",
    "failure to respond": "silence has a cost",
    "at your convenience": "on your time",
    "please resubmit": "repeat the work",
    "allow 30 days": "you wait",
    "check back later": "you keep watch",
    "action required": "your next task",
    "keep a copy": "you archive it",
    "verify your identity": "prove who you are",
    "upload a photo": "you supply evidence",
    "call us": "you make the call",
    "print and sign": "find a printer",
    "complete the form": "you enter the data",
    "provide proof": "you document it",
    "follow up": "you track it",
    "log in": "you need access",
    "submit a request": "you initiate it",
    "create an account": "you enroll",
    "renew annually": "repeat yearly",
    "by mail only": "you pay postage",
    "bring a copy": "you carry records",
    "check your email": "you monitor it",
    "appeal the decision": "you contest it",
}
style = json.loads(Path("style.json").read_text())
