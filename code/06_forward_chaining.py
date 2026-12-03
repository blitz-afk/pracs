facts = {
    "rain"
}
rules = {
    "rain":"wet_ground",
    "wet_ground":"slippery_ground",
    "cloudy":"might_rain"
}

def forward_chaining(facts,rules):
    while True :
        newFact = False

        for condition,result in rules.items():
            if condition in facts and result not in facts :
                facts.add(result)
                print("new fact: ", result)
                newFact=True
        if not newFact:
            break
    return facts

result = forward_chaining(facts,rules)
print(result)
