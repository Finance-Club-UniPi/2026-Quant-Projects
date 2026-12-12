"""Generate the GitHub Pages site using only the Python standard library."""
import json
from html import escape as e
from pathlib import Path

ROOT = Path(__file__).resolve().parent
data = json.loads((ROOT / 'data/projects.json').read_text())
members = {m['id']: m for m in data['members']}
details = {
 'discrete-probability-distributions': ('Probability', 'Discrete random variables, probability mass functions, expected value, standard deviation, and binomial and negative binomial distributions.'),
 'credit-risk': ('Risk management', 'Borrower credit assessment and default prediction using logistic regression and decision trees, with ROC-AUC for model evaluation.'),
 'introduction-to-fixed-income': ('Fixed income', 'An introduction to fixed-income securities, bond valuation, yield to maturity, Macaulay and modified duration, and key risks.'),
 'principal-component-analysis': ('Statistical learning', 'Dimensionality reduction through variance maximization: covariance matrices, eigenvalues, eigenvectors, and principal components.'),
 'bayes-theorem-and-conditional-probability': ('Probability', 'Conditional probability, Bayes’ theorem, and why reversing a conditional probability can lead to the wrong conclusion.'),
 'introduction-to-statistical-learning': ('Statistical learning', 'Prediction and inference, parametric and non-parametric methods, and the relationship between flexibility and interpretability.'),
 'linear-regression': ('Statistical learning', 'An introduction to linear regression, based on Chapter 3 of An Introduction to Statistical Learning.'),
 'law-of-large-numbers-and-central-limit-theorem': ('Probability', 'Two fundamental limit theorems, illustrated through simulations and examples from finance.'),
 'option-pricing-with-one-step-binomial-trees': ('Derivatives', 'Pricing European options using a one-step binomial tree, no-arbitrage reasoning, and a replicating portfolio.'),
 'foundations-of-probability-theory': ('Probability', 'Classical, frequentist, and subjective interpretations of probability, probability axioms, and conditioning.'),
 'value-at-risk-methods-and-limitations': ('Risk management', 'Historical simulation, the parametric method, and Monte Carlo simulation: how they estimate VaR and where their limitations lie.'),
 'yield-curve-construction-bootstrapping-and-nelson-siegel': ('Fixed income', 'From market bond prices to spot rates: bootstrapping cash flows and fitting a Nelson-Siegel yield curve.'),
 'yield-curve-modelling-nelson-siegel-and-svensson': ('Fixed income', 'An introduction to the Nelson-Siegel and Svensson models for the term structure of interest rates.'),
 'financial-derivatives-and-option-greeks': ('Derivatives', 'An overview of financial derivatives, option sensitivities, and their role in hedging and risk management.')
}

def shell(title, active, body):
    nav = ''.join(f'<a href="{href}"'+(' aria-current="page"' if name == active else '')+f'>{name}</a>' for name,href in [('Projects','index.html'),('Members','members.html')])
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} | Finance Club UniPi</title><meta name="description" content="Explore the Finance Club UniPi quantitative finance presentations and the members behind them.">
<meta property="og:title" content="2026 Quant Projects · Finance Club UniPi"><meta property="og:description" content="Probability, statistical learning, derivatives, risk, and fixed income. Explore our members’ presentations.">
<meta name="theme-color" content="#002e51"><link rel="icon" href="assets/favicon.svg" type="image/svg+xml"><script src="assets/theme.js?v=1"></script><link rel="stylesheet" href="assets/style.css?v=branding-2"></head>
<body><a class="skip" href="#main">Skip to content</a>
<header><div class="nav-wrap"><a class="brand" href="index.html"><span class="club-logo"><img src="assets/club-logo.svg" alt="Finance Club UniPi" width="260" height="112"></span><span class="brand-department">Quantitative Finance Department</span></a><nav aria-label="Main navigation">{nav}<button id="theme-toggle" class="theme-toggle" type="button" aria-label="Dark mode" aria-pressed="false" hidden><svg aria-hidden="true" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.7"><path d="M20.5 13A8.5 8.5 0 0 1 11 3.5 8.5 8.5 0 1 0 20.5 13Z"/></svg></button></nav></div></header>
<main id="main">{body}</main>
<footer><div><strong>Finance Club UniPi</strong><span>Quantitative Finance Department · 2026</span></div><p>Student presentations for educational purposes.</p><a href="https://github.com/Finance-Club-UniPi/2026-Quant-Projects">View on GitHub</a></footer>
<script src="assets/site.js" defer></script></body></html>'''

rows=[]
for p in data['projects']:
    pid=p['id'];topic,summary=details[pid]
    names=', '.join(members[mid]['name'] for mid in p['authorIds'])
    author_links=', '.join(f'<a href="members.html#{e(mid)}">{e(members[mid]["name"])}</a>' for mid in p['authorIds'])
    available=(ROOT/'presentations'/p['filename']).is_file()
    thumb=f'assets/thumbnails/{pid}.png' if (ROOT/'assets/thumbnails'/f'{pid}.png').is_file() else 'assets/cover.svg'
    image=f'<img src="{thumb}" alt="{e(p["title"])} — presentation cover" loading="lazy" width="320" height="180">'
    media=f'<a class="cover" href="presentations/{e(p["filename"])}" aria-label="Open {e(p["title"])} PDF">{image}</a>' if available else f'<div class="cover placeholder-cover"><span>{e(topic)}</span><strong>{e(p["title"])}</strong></div>'
    action=f'<a class="resource" href="presentations/{e(p["filename"])}">View slides <span>PDF</span></a>' if available else '<span class="pending-slides">Slides coming soon</span>'
    rows.append(f'<article class="project" id="{pid}" data-topic="{e(topic)}" data-search="{e((p["title"]+" "+names+" "+topic).lower())}">{media}<div class="project-body"><p class="topic">{e(topic)}</p><h2>{e(p["title"])}</h2><p class="authors">{author_links}</p><p class="summary">{e(summary)}</p>{action}</div></article>')

topics=list(dict.fromkeys(details[p['id']][0] for p in data['projects']))
filters='<button type="button" class="filter active" data-filter="all" aria-pressed="true">All projects</button>'+''.join(f'<button type="button" class="filter" data-filter="{e(t)}" aria-pressed="false">{e(t)}</button>' for t in topics)
body=f'''<section class="intro"><p class="eyebrow">2026 PROJECT SHOWCASE</p><h1>Ideas, models<br>and the mathematics<br class="mobile-break"> behind finance.</h1><p class="lede">A collection of presentations by our Quantitative Finance Department, exploring probability, statistical learning, derivatives, risk, and fixed income.</p><div class="intro-meta"><span>{len(data['projects'])} presentations</span><span>Finance Club UniPi</span></div></section>
<section class="catalogue" aria-label="Project catalogue"><div class="section-heading"><h2>Explore the projects</h2><label class="search"><span class="sr-only">Search projects or members</span><input id="search" type="search" placeholder="Search projects or members…"></label></div><div class="filters" aria-label="Filter by topic">{filters}</div><p class="result-count" id="result-count" role="status">Showing all {len(data['projects'])} presentations</p><div id="project-list">{''.join(rows)}</div><p id="no-results" hidden>No matching projects. Try another name, topic, or title.</p></section>'''
(ROOT/'index.html').write_text(shell('2026 Quant Projects','Projects',body))

cards=[]
for m in data['members']:
    projects=[p for p in data['projects'] if m['id'] in p['authorIds']]
    initials=''.join(w[0] for w in m['name'].split()[:2]) if not m['name'].startswith('Presenter to be announced') else '?'
    status=('<p class="topic">'+e(m['role'])+'</p>' if m.get('role') else '') + ('<span class="credit-pending">Name to be confirmed</span>' if m['placeholder'] else '')
    links=''.join(f'<li><a href="index.html#{p["id"]}">{e(p["title"])}</a></li>' for p in projects)
    linkedin=f'<a class="linkedin" href="{e(m["linkedin"])}" rel="noopener noreferrer" target="_blank">LinkedIn<span class="sr-only"> (opens in a new tab)</span></a>' if m.get('linkedin') else ''
    cards.append(f'<article class="member" id="{m["id"]}"><div class="avatar" aria-hidden="true">{initials}</div><div><h2>{e(m["name"])}</h2>{status}<p class="member-label">Presentations</p><ul>{links}</ul>{linkedin}</div></article>')
body=f'''<section class="intro members-intro"><p class="eyebrow">THE PEOPLE BEHIND THE PROJECTS</p><h1>Our members.</h1><p class="lede">Meet the presenters and explore their contributions to the 2026 showcase.</p></section><section class="member-grid" aria-label="Members and presentation credits">{''.join(cards)}</section>'''
(ROOT/'members.html').write_text(shell('Members','Members',body))
print('Built Projects and Members pages with',sum((ROOT/'presentations'/p['filename']).is_file() for p in data['projects']),'PDFs.')
