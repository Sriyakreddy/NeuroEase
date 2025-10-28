
# Demo WCAG scanner: returns a sample report you can later replace with axe-core based results.
def run_wcag_sample():
    return {
        'page': 'demo',
        'wcag_score': 72,
        'issues': [
            {'id':'color-contrast', 'severity':'critical', 'description':'Low contrast on primary CTA'},
            {'id':'missing-alt', 'severity':'moderate', 'description':'Images missing alt attributes'},
        ]
    }
