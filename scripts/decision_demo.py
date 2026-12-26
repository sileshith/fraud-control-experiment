"""Pure toy classifier of preregistered rules; never a deployment decision."""

def classify(qa, validation, look, primary, g1, g2, harm_stop=False, practical='unassessed'):
    """Statuses must come from independently validated analysis, not from this function."""
    if type(qa) is not bool or type(validation) is not bool:
        raise ValueError('qa and validation must be explicit booleans')
    if not qa:
        return {'category': 'INVALID', 'action': 'NO_DECISION', 'deployment_allowed': False}
    if not validation:
        return {'category': 'VALIDATION_PENDING', 'action': 'NO_DECISION', 'deployment_allowed': False}
    if type(look) is not int or look not in (1, 2, 3):
        raise ValueError('look must be 1, 2 or 3')
    if primary not in ('reduction', 'increase', 'none'):
        raise ValueError('invalid primary boundary status')
    if g1 not in ('pass', 'fail', 'uncertain') or g2 not in ('pass', 'fail', 'uncertain'):
        raise ValueError('invalid guardrail status')
    if type(harm_stop) is not bool or (look == 3 and harm_stop):
        raise ValueError('harm stop is an early-look safety flag')
    if practical not in ('acceptable', 'uncertain', 'unassessed'):
        raise ValueError('invalid practical relevance status')
    safe = g1 == 'pass' and g2 == 'pass'
    if harm_stop:
        category, action = 'HARM_SAFETY_STOP', 'DEMO_HOLD'
    elif look < 3 and not (primary == 'reduction' and safe):
        category, action = 'CONTINUE', 'CONTINUE'
    elif primary == 'increase':
        category, action = 'HARMFUL_PRIMARY', 'DEMO_HOLD'
    elif 'fail' in (g1, g2):
        category, action = 'GUARDRAIL_UNACCEPTABLE', 'DEMO_HOLD'
    elif primary == 'reduction' and not safe:
        category, action = 'BENEFIT_GUARDRAIL_UNCERTAIN', 'DEMO_HOLD'
    elif primary == 'reduction':
        category = 'BENEFICIAL' if practical == 'acceptable' else 'BENEFIT_PRACTICAL_UNCERTAIN'
        action = 'DEMO_SHIP_CONDITIONAL'
    else:
        category, action = 'INCONCLUSIVE', 'DEMO_HOLD'
    return {'category': category, 'action': action, 'deployment_allowed': False}
