import numpy as np


def expected_loss(losses):
    return np.mean(losses)


def value_at_risk(losses, confidence_level=0.95):
    return np.percentile(losses, confidence_level * 100)


def expected_shortfall(losses, confidence_level=0.95):
    var = value_at_risk(losses, confidence_level)
    tail_losses = losses[losses >= var]
    return np.mean(tail_losses)
