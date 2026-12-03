def bayesian(prior,likelihood,evidence):
    return likelihood * (prior/evidence)

bayesian(0.01,0.9,0.05)
