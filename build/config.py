"""
config.py — Single source of truth for nationalcourier.pk

Site 08 of 16 in the Pakistani PBN network.
Content DNA: Myth Buster
Design direction: Forward Killer (#4)

All page metadata, categories, navigation, voice persona, and Content DNA
templates live here. Every other module imports from this one.

LESSON-1 ENFORCEMENT: This file contains NO body prose. Page body content
is generated per-page in /content/<pid>.py. Never share body text across pages.
"""

from collections import OrderedDict

# =============================================================================
# SITE-LEVEL CONFIGURATION
# =============================================================================

SITE = {
    'domain': 'nationalcourier.pk',
    'name': 'National Courier',
    'short_name': 'NC',
    'tagline': "Busting Common Myths About Pakistan's Services & Telecom",
    'base_url': 'https://www.nationalcourier.pk',
    'language': 'en',
    'language_label': 'English',
    'locale': 'en_PK',
    'country': 'Pakistan',
    'audience': 'Pakistani consumers, students, freelancers, small business owners',
    'content_dna': 'Myth Buster',
    'design_direction': 'Forward Killer (#4) — WhatsApp-bubble myth vs verified-blue fact-card',
    'twitter_handle': '@nationalcourier',
    'og_image': '/img/og-default.png',
    'logo_text': 'NationalCourier',
    'site_number': 8,
    'sibling_sites_total': 16,
}

# =============================================================================
# VOICE PERSONA — applied to every page's body text
# =============================================================================

VOICE_PERSONA = """
Friendly myth-buster who's tired of seeing bad advice recycled on Pakistani
Facebook groups and WhatsApp forwards. Writes like someone correcting their
friend's wrong information — not mean, but firm.

Tone signals:
- "I know everyone says you need a stamp paper for this. You don't. That rule
  changed in 2023."
- "No, your phone won't explode from fast charging. Let me explain why."
- "That viral WhatsApp message about BISP registration? Completely wrong.
  Here's what actually works."

Pakistani English conventions:
- Use Rs. (not PKR or ₨) for money
- Use CNIC, challan, "load" naturally
- Use "challan", "fard", "intiqal" without italicizing — these are common terms
- Spell out activation codes exactly (e.g., *117*11#, dial as shown)

Banned AI-prose patterns:
- "In today's fast-paced world..."
- "When it comes to..."
- "Look no further..."
- "Nestled in..."
- "Boasts..."
- "According to..." used as filler
- "In our experience..." used as filler
- "It's worth noting that..."
- "Without further ado..."

Rules:
- Burstiness mandatory: vary sentence length aggressively. Short. Medium length
  with a clause or two. Then a longer one that develops the point, adds a
  parenthetical, and ends with a soft turn.
- No quota'd phrasing. No "First/Second/Third" templates that repeat across pages.
- Every fact-correction must be backed by source or specific verification detail
  (date, portal URL, document reference).
- Occasionally call out specific bad advice sources by name: "That viral Facebook
  post from 2022 saying...", "Some YouTube channels still tell you...".
"""

# =============================================================================
# CONTENT DNA TEMPLATE — Myth Buster structure (applied to EVERY page)
# =============================================================================

CONTENT_DNA = {
    'name': 'Myth Buster',
    'page_structure': [
        'intro_paragraph_definitional',     # ~80–100 words, AEO-extractable
        'myths_box',                         # 3-4 common myths listed with ❌
        'myth_bust_section',                 # each myth busted: WhatsApp bubble + verified card
        'real_process_section',              # "The Actual Facts" — 3-5 H2 blocks
        'comparison_or_data_section',        # table where useful (telecom, calculators, etc.)
        'faq_section',                       # 4-6 unique Q&As per page
    ],
    'forward_killer_pattern': {
        # In the Forward Killer design, every myth-bust uses this pattern:
        'myth_bubble': {
            'wrapper_class': 'fwd-bubble',
            'forward_label': '↳ Forwarded many times',
            'x_badge': True,        # red X badge top-right of bubble
            'voice': 'colloquial Pakistani — Urdu/English mix where natural',
        },
        'fact_card': {
            'wrapper_class': 'fact-card',
            'verified_header': 'National Courier — Verified',
            'tick_icon': True,      # blue verified-tick
            'voice': 'firm, factual, source-cited',
        },
    },
    'word_count_bands': {
        'telecom': (1500, 2500),
        'government_scheme': (1200, 2000),
        'utility_bill': (1000, 1500),
        'calculator': (800, 1200),
        'pbn_article': (800, 1200),
        'evergreen_other': (1100, 1800),
        'homepage': (600, 900),
    },
    'myths_box_html': """
<div class="myths-box" role="region" aria-label="Common myths about this topic">
  <div class="myths-label">Common Myths About {topic}</div>
  <ul class="myths-list">
    {myth_items}
  </ul>
</div>""",
    'myth_bubble_html': """
<div class="myth-bust">
  <div class="fwd-bubble">
    <span class="fwd-x" aria-hidden="true">×</span>
    <div class="fwd-label">{forward_label}</div>
    <div class="fwd-msg">{myth_text}</div>
  </div>
  <div class="fact-card">
    <div class="fact-verified">
      <span class="fact-tick" aria-hidden="true">✓</span>
      National Courier — Verified
    </div>
    <div class="fact-body">{fact_text}</div>
  </div>
</div>""",
}

# =============================================================================
# CATEGORY DEFINITIONS — labels, slugs (informational only, no /category/ pages), nav grouping
# =============================================================================

CATEGORIES = OrderedDict([
    ('homepage',     {'label': 'Home',             'nav_group': None,         'order':  0}),
    ('telecom',      {'label': 'Telecom Packages', 'nav_group': 'Telecom',    'order':  1}),
    ('cm_punjab',    {'label': 'CM Punjab Schemes','nav_group': 'Schemes',    'order':  2}),
    ('bisp',         {'label': 'BISP & Ehsaas',    'nav_group': 'Schemes',    'order':  3}),
    ('electricity',  {'label': 'Electricity Bills','nav_group': 'Bills',      'order':  4}),
    ('gas',          {'label': 'Gas Bills',        'nav_group': 'Bills',      'order':  5}),
    ('nadra',        {'label': 'NADRA & CNIC',     'nav_group': 'ID & Travel','order':  6}),
    ('passport',     {'label': 'Passport',         'nav_group': 'ID & Travel','order':  7}),
    ('vehicle',      {'label': 'Vehicle & Traffic','nav_group': 'Vehicle',    'order':  8}),
    ('driving',      {'label': 'Driving License',  'nav_group': 'Vehicle',    'order':  9}),
    ('solar',        {'label': 'Solar Energy',     'nav_group': 'Energy',     'order': 10}),
    ('pta',          {'label': 'PTA & Mobile',     'nav_group': 'Mobile',     'order': 11}),
    ('tax',          {'label': 'Income Tax & FBR', 'nav_group': 'Money',      'order': 12}),
    ('wallets',      {'label': 'Mobile Wallets',   'nav_group': 'Money',      'order': 13}),
    ('housing',      {'label': 'Housing & Property','nav_group': 'Property',  'order': 14}),
    ('calculator',   {'label': 'Calculators',      'nav_group': 'Tools',      'order': 15}),
    ('pbn',          {'label': 'Articles',         'nav_group': 'Articles',   'order': 16}),
])


# =============================================================================
# PAGES — Master dictionary keyed by PID
#
# Per LESSON-6: always reference content by PID. Never assume PID order matches
# build order. Build scripts must `assert PAGES[pid]['h1'] == expected_h1`.
# =============================================================================

def _p(pid, slug, h1, category, **kwargs):
    """Helper to build a page dict consistently."""
    base = {
        'pid': pid,
        'slug': slug,
        'h1': h1,
        'category': category,
    }
    base.update(kwargs)
    return (pid, base)


PAGES = OrderedDict([

    # ---- 1A: Homepage + Utility ----------------------------------------------
    _p('HOME', '/', 'National Courier — Busting Common Myths About Pakistan\'s Services & Telecom',
       'homepage', is_homepage=True, in_sitemap=True),

    _p('NOTFOUND', '/404.html', 'Page Not Found',
       'homepage', is_404=True, in_sitemap=False),

    # ---- 1B: Telecom (T1–T18) -----------------------------------------------
    _p('T1',  '/jazz-call-packages/',         'Jazz Call Packages',        'telecom', operator='Jazz',       package_type='call'),
    _p('T2',  '/jazz-internet-packages/',     'Jazz Internet Packages',    'telecom', operator='Jazz',       package_type='internet'),
    _p('T3',  '/jazz-sms-packages/',          'Jazz SMS Packages',         'telecom', operator='Jazz',       package_type='sms'),
    _p('T4',  '/telenor-call-packages/',      'Telenor Call Packages',     'telecom', operator='Telenor',    package_type='call'),
    _p('T5',  '/telenor-internet-packages/',  'Telenor Internet Packages', 'telecom', operator='Telenor',    package_type='internet'),
    _p('T6',  '/telenor-sms-packages/',       'Telenor SMS Packages',      'telecom', operator='Telenor',    package_type='sms'),
    _p('T7',  '/ufone-call-packages/',        'Ufone Call Packages',       'telecom', operator='Ufone',      package_type='call'),
    _p('T8',  '/ufone-internet-packages/',    'Ufone Internet Packages',   'telecom', operator='Ufone',      package_type='internet'),
    _p('T9',  '/ufone-sms-packages/',         'Ufone SMS Packages',        'telecom', operator='Ufone',      package_type='sms'),
    _p('T10', '/warid-call-packages/',        'Warid Call Packages',       'telecom', operator='Warid',      package_type='call'),
    _p('T11', '/warid-internet-packages/',    'Warid Internet Packages',   'telecom', operator='Warid',      package_type='internet'),
    _p('T12', '/warid-sms-packages/',         'Warid SMS Packages',        'telecom', operator='Warid',      package_type='sms'),
    _p('T13', '/zong-call-packages/',         'Zong Call Packages',        'telecom', operator='Zong',       package_type='call'),
    _p('T14', '/zong-internet-packages/',     'Zong Internet Packages',    'telecom', operator='Zong',       package_type='internet'),
    _p('T15', '/zong-sms-packages/',          'Zong SMS Packages',         'telecom', operator='Zong',       package_type='sms'),
    _p('T16', '/nayatel-internet-packages/',  'Nayatel Internet Packages', 'telecom', operator='Nayatel',    package_type='internet'),
    _p('T17', '/ptcl-internet-packages/',     'PTCL Internet Packages',    'telecom', operator='PTCL',       package_type='internet'),
    _p('T18', '/stormfibre-internet-packages/','StormFibre Internet Packages','telecom',operator='StormFibre',package_type='internet'),

    # ---- 1C: CM Punjab Schemes (A1–A28) -------------------------------------
    _p('A1',  '/cm-punjab-laptop-scheme-apply-online/',     'How to Apply for CM Punjab Laptop Scheme Online',           'cm_punjab'),
    _p('A2',  '/cm-punjab-laptop-scheme-eligibility/',      'CM Punjab Laptop Scheme Eligibility Criteria',              'cm_punjab'),
    _p('A3',  '/cm-punjab-laptop-scheme-merit-list/',       'How to Check CM Punjab Laptop Scheme Merit List',           'cm_punjab'),
    _p('A4',  '/honhaar-scholarship-apply-online/',         'How to Apply for Honhaar Scholarship Program Online',       'cm_punjab'),
    _p('A5',  '/honhaar-scholarship-eligibility/',          'Honhaar Scholarship Eligibility Requirements',              'cm_punjab'),
    _p('A6',  '/cm-punjab-ration-card-apply/',              'How to Apply for CM Punjab Ration Card Program',            'cm_punjab'),
    _p('A7',  '/cm-punjab-asan-karobar-scheme/',            'How to Apply for CM Punjab Asan Karobar Scheme',            'cm_punjab'),
    _p('A8',  '/cm-punjab-green-tractor-program/',          'How to Apply for CM Punjab Green Tractor Program',          'cm_punjab'),
    _p('A9',  '/cm-punjab-e-bike-scheme/',                  'How to Apply for CM Punjab E-Bike Scheme',                  'cm_punjab'),
    _p('A10', '/e-taxi-scheme-punjab/',                     'How to Apply for E-Taxi Scheme Punjab',                     'cm_punjab'),
    _p('A11', '/cm-punjab-roshan-gharana-solar-scheme/',    'How to Apply for Roshan Gharana Solar Panel Scheme',        'cm_punjab'),
    _p('A12', '/cm-punjab-health-card-sehat-card/',         'How to Get CM Punjab Health Card (Sehat Card Plus)',        'cm_punjab'),
    _p('A13', '/cm-punjab-female-ambassador-program/',      'How to Apply for CM Punjab Female Ambassador Program',      'cm_punjab'),
    _p('A14', '/dhee-rani-program-apply/',                  'How to Apply for Dhee Rani Program',                        'cm_punjab'),
    _p('A15', '/cm-punjab-green-credit-program/',           'How to Apply for CM Punjab Green Credit Program',           'cm_punjab'),
    _p('A16', '/cm-punjab-nigahban-card/',                  'How to Apply for CM Punjab Nigahban Card',                  'cm_punjab'),
    _p('A17', '/cm-punjab-livestock-card-scheme/',          'How to Apply for CM Punjab Livestock Card Scheme',          'cm_punjab'),
    _p('A18', '/cm-punjab-solar-tubewell-scheme/',          'How to Apply for CM Punjab Solar Tubewell Scheme',          'cm_punjab'),
    _p('A19', '/cm-punjab-farm-mechanization-loan/',        'How to Apply for CM Punjab Farm Mechanization Loan',        'cm_punjab'),
    _p('A20', '/apni-chhat-apna-ghar-scheme-punjab/',       'How to Apply for Apni Chhat Apna Ghar Scheme (CM Punjab)',  'cm_punjab'),
    _p('A21', '/cm-punjab-internship-program/',             'How to Apply for CM Punjab Internship Program',             'cm_punjab'),
    _p('A22', '/zewar-e-taleem-card-balance-check/',        'How to Check Zewar-e-Taleem Program Card Balance',          'cm_punjab'),
    _p('A23', '/cm-punjab-clinic-on-wheels/',               'CM Punjab Clinic on Wheels Program – Complete Guide',       'cm_punjab'),
    _p('A24', '/cm-punjab-ginger-subsidy-program/',         'How to Apply for Ginger Cultivation Subsidy Program',       'cm_punjab'),
    _p('A25', '/all-cm-punjab-schemes/',                    'List of All CM Punjab Schemes – Complete Guide',            'cm_punjab', is_hub=True),
    _p('A26', '/cm-punjab-schemes-for-students/',           'CM Punjab Schemes for Students',                            'cm_punjab', is_hub=True),
    _p('A27', '/cm-punjab-schemes-for-farmers/',            'CM Punjab Schemes for Farmers',                             'cm_punjab', is_hub=True),
    _p('A28', '/cm-punjab-schemes-for-women/',              'CM Punjab Schemes for Women',                               'cm_punjab', is_hub=True),

    # ---- 1D: BISP / Ehsaas (B1–B15) -----------------------------------------
    _p('B1',  '/bisp-eligibility-check-8171/',              'How to Check BISP Eligibility Through 8171 Web Portal',     'bisp'),
    _p('B2',  '/bisp-8171-registration/',                   'How to Register for BISP 8171 – New Registration Guide',    'bisp'),
    _p('B3',  '/bisp-payment-check-by-cnic/',               'How to Check BISP Payment Status by CNIC',                  'bisp'),
    _p('B4',  '/ehsaas-program-eligibility-check/',         'How to Check Ehsaas Program Eligibility by CNIC',           'bisp'),
    _p('B5',  '/bisp-payment-through-easypaisa/',           'How to Receive BISP Payment Through Easypaisa',             'bisp'),
    _p('B6',  '/bisp-payment-through-jazzcash/',            'How to Receive BISP Payment Through JazzCash',              'bisp'),
    _p('B7',  '/bisp-taleemi-wazaif-check/',                'How to Check BISP Taleemi Wazaif Online',                   'bisp'),
    _p('B8',  '/ehsaas-kafalat-program-registration/',      'How to Register for Ehsaas Kafalat Program',                'bisp'),
    _p('B9',  '/8171-sms-service-guide/',                   'How to Use 8171 SMS Service to Check BISP Status',          'bisp'),
    _p('B10', '/bisp-complaint-portal/',                    'How to File Complaint on BISP 8171 Portal',                 'bisp'),
    _p('B11', '/bisp-eligibility-criteria/',                'BISP Eligibility Criteria Explained',                       'bisp'),
    _p('B12', '/bisp-cnic-update/',                         'How to Update CNIC for BISP Registration',                  'bisp'),
    _p('B13', '/bisp-documents-required/',                  'Documents Required for BISP Registration',                  'bisp'),
    _p('B14', '/benazir-hari-card-check/',                  'How to Check Benazir Hari Card Status by CNIC',             'bisp'),
    _p('B15', '/bisp-vs-ehsaas-difference/',                'Difference Between BISP and Ehsaas Program',                'bisp'),

    # ---- 1E: Electricity (C1–C25) -------------------------------------------
    _p('C1',  '/lesco-bill-online-check/',                  'How to Check LESCO Bill Online by Reference Number',        'electricity', disco='LESCO'),
    _p('C2',  '/mepco-bill-online-check/',                  'How to Check MEPCO Bill Online',                            'electricity', disco='MEPCO'),
    _p('C3',  '/fesco-bill-online-check/',                  'How to Check FESCO Bill Online',                            'electricity', disco='FESCO'),
    _p('C4',  '/iesco-bill-online-check/',                  'How to Check IESCO Bill Online',                            'electricity', disco='IESCO'),
    _p('C5',  '/gepco-bill-online-check/',                  'How to Check GEPCO Bill Online',                            'electricity', disco='GEPCO'),
    _p('C6',  '/pesco-bill-online-check/',                  'How to Check PESCO Bill Online',                            'electricity', disco='PESCO'),
    _p('C7',  '/hesco-bill-online-check/',                  'How to Check HESCO Bill Online',                            'electricity', disco='HESCO'),
    _p('C8',  '/qesco-bill-online-check/',                  'How to Check QESCO Bill Online',                            'electricity', disco='QESCO'),
    _p('C9',  '/sepco-bill-online-check/',                  'How to Check SEPCO Bill Online',                            'electricity', disco='SEPCO'),
    _p('C10', '/tesco-bill-online-check/',                  'How to Check TESCO Bill Online',                            'electricity', disco='TESCO'),
    _p('C11', '/k-electric-bill-online-check/',             'How to Check K-Electric Bill Online',                       'electricity', disco='K-Electric'),
    _p('C12', '/electricity-bill-reference-number/',        'How to Find Your Electricity Bill Reference Number',        'electricity'),
    _p('C13', '/pay-electricity-bill-jazzcash/',            'How to Pay Electricity Bill Through JazzCash',              'electricity'),
    _p('C14', '/pay-electricity-bill-easypaisa/',           'How to Pay Electricity Bill Through Easypaisa',             'electricity'),
    _p('C15', '/pay-electricity-bill-bank-app/',            'How to Pay WAPDA Bill Through Bank App',                    'electricity'),
    _p('C16', '/lesco-new-connection-apply/',               'How to Apply for New LESCO Electricity Connection',         'electricity', disco='LESCO'),
    _p('C17', '/mepco-new-connection-apply/',               'How to Apply for New MEPCO Electricity Connection',         'electricity', disco='MEPCO'),
    _p('C18', '/how-to-read-electricity-bill-pakistan/',    'How to Read Your Electricity Bill in Pakistan',             'electricity'),
    _p('C19', '/fpa-on-electricity-bill/',                  'What is FPA on Electricity Bill',                           'electricity'),
    _p('C20', '/qta-on-electricity-bill/',                  'What is QTA on Electricity Bill',                           'electricity'),
    _p('C21', '/wapda-bill-sms-alerts/',                    'How to Register for WAPDA Bill SMS Alerts',                 'electricity'),
    _p('C22', '/download-duplicate-electricity-bill/',      'How to Download Duplicate Electricity Bill as PDF',         'electricity'),
    _p('C23', '/electricity-slab-system-pakistan/',         'How Electricity Slab System Works in Pakistan',             'electricity'),
    _p('C24', '/protected-vs-non-protected-consumer/',      'Protected vs Non-Protected Consumer Explained',             'electricity'),
    _p('C25', '/complaint-wrong-electricity-bill/',         'How to File Complaint Against Wrong Electricity Bill',      'electricity'),

    # ---- 1F: Gas (D1–D13) ---------------------------------------------------
    _p('D1',  '/sngpl-bill-online-check/',                  'How to Check SNGPL Bill Online by Consumer Number',         'gas', utility='SNGPL'),
    _p('D2',  '/ssgc-bill-online-check/',                   'How to Check SSGC Bill Online',                             'gas', utility='SSGC'),
    _p('D3',  '/sui-gas-consumer-number/',                  'How to Find Your Sui Gas Consumer Number',                  'gas'),
    _p('D4',  '/pay-gas-bill-jazzcash/',                    'How to Pay Sui Gas Bill Through JazzCash',                  'gas'),
    _p('D5',  '/pay-gas-bill-easypaisa/',                   'How to Pay Sui Gas Bill Through Easypaisa',                 'gas'),
    _p('D6',  '/sngpl-new-connection-apply/',               'How to Apply for New SNGPL Gas Connection',                 'gas', utility='SNGPL'),
    _p('D7',  '/ssgc-new-connection-apply/',                'How to Apply for New SSGC Gas Connection',                  'gas', utility='SSGC'),
    _p('D8',  '/complaint-wrong-gas-bill/',                 'How to File Complaint for Wrong Gas Bill',                  'gas'),
    _p('D9',  '/report-gas-leakage-pakistan/',              'How to Report Gas Leakage – Helplines Guide',               'gas'),
    _p('D10', '/how-to-read-gas-bill-pakistan/',            'How to Read Your Sui Gas Bill',                             'gas'),
    _p('D11', '/gas-bill-payment-status-check/',            'How to Check Sui Gas Bill Payment Status',                  'gas'),
    _p('D12', '/sngpl-vs-ssgc-coverage/',                   'SNGPL vs SSGC – Which Covers Your Area',                    'gas'),
    _p('D13', '/gas-connection-transfer/',                  'How to Transfer Gas Connection to New Owner',               'gas'),

    # ---- 1G: NADRA / CNIC (E1–E15) ------------------------------------------
    _p('E1',  '/new-cnic-apply-documents/',                 'How to Apply for New CNIC – Documents Checklist',           'nadra'),
    _p('E2',  '/cnic-renewal-online-nadra/',                'How to Renew CNIC Online Through Pak Identity Portal',      'nadra'),
    _p('E3',  '/cnic-tracking-status/',                     'How to Track CNIC Application Status Online',               'nadra'),
    _p('E4',  '/cnic-verification-online/',                 'How to Verify CNIC Online by CNIC Number',                  'nadra'),
    _p('E5',  '/change-address-on-cnic/',                   'How to Change Address on CNIC',                             'nadra'),
    _p('E6',  '/change-name-cnic-after-marriage/',          'How to Change Name on CNIC After Marriage',                 'nadra'),
    _p('E7',  '/b-form-online-apply/',                      'How to Apply for B-Form Online for Children',               'nadra'),
    _p('E8',  '/nicop-apply-overseas-pakistanis/',          'How to Apply for NICOP – Overseas Pakistanis Guide',        'nadra'),
    _p('E9',  '/nadra-frc-apply/',                          'How to Apply for Family Registration Certificate',          'nadra'),
    _p('E10', '/duplicate-cnic-lost-damaged/',              'How to Get Duplicate CNIC if Lost or Damaged',              'nadra'),
    _p('E11', '/cnic-first-time-documents/',                'Documents Required for CNIC – First Time Applicants',       'nadra'),
    _p('E12', '/cnic-vs-smart-cnic-difference/',            'CNIC vs Smart CNIC – What is the Difference',               'nadra'),
    _p('E13', '/nadra-succession-certificate/',             'How to Apply for Succession Certificate Through NADRA',     'nadra'),
    _p('E14', '/nadra-pak-identity-app/',                   'How to Use NADRA Pak Identity Mobile App',                  'nadra'),
    _p('E15', '/pay-nadra-fee-easypaisa-jazzcash/',         'How to Pay NADRA Fee Through Easypaisa or JazzCash',        'nadra'),

    # ---- 1H: Passport (F1–F13) ----------------------------------------------
    _p('F1',  '/passport-renewal-online-pakistan/',         'How to Renew Pakistan Passport Online – DGIP Portal',       'passport'),
    _p('F2',  '/passport-tracking-status/',                 'How to Track Pakistan Passport Application Status',         'passport'),
    _p('F3',  '/e-passport-pakistan-apply/',                'How to Apply for E-Passport in Pakistan',                   'passport'),
    _p('F4',  '/passport-documents-required/',              'Documents Required for Pakistan Passport',                  'passport'),
    _p('F5',  '/passport-fee-asaan-app/',                   'How to Pay Passport Fee Through Passport Asaan App',        'passport'),
    _p('F6',  '/child-passport-pakistan/',                  'How to Apply for Child Passport in Pakistan',               'passport'),
    _p('F7',  '/normal-vs-urgent-vs-fast-track-passport/',  'Normal vs Urgent vs Fast Track Passport Explained',         'passport'),
    _p('F8',  '/passport-online-overseas-pakistanis/',      'How to Apply for Passport Online for Overseas Pakistanis',  'passport'),
    _p('F9',  '/passport-collection-rpo/',                  'How to Get Passport from RPO After Dispatch',               'passport'),
    _p('F10', '/passport-office-timings-pakistan/',         'Pakistan Passport Office Timings and Working Days',         'passport'),
    _p('F11', '/change-name-on-passport/',                  'How to Change Name on Pakistan Passport',                   'passport'),
    _p('F12', '/official-diplomatic-passport/',             'How to Apply for Official and Diplomatic Passport',         'passport'),
    _p('F13', '/replace-lost-damaged-passport/',            'How to Replace Lost or Damaged Pakistan Passport',          'passport'),

    # ---- 1I: Vehicle & Traffic (G1–G18) -------------------------------------
    _p('G1',  '/mtmis-vehicle-verification-punjab/',        'How to Check Vehicle Registration Online – MTMIS Punjab',   'vehicle'),
    _p('G2',  '/vehicle-verification-number-plate/',        'How to Check Vehicle Ownership by Number Plate',            'vehicle'),
    _p('G3',  '/token-tax-check-online-punjab/',            'How to Check Token Tax Status Online – MTMIS',              'vehicle'),
    _p('G4',  '/e-challan-check-by-cnic/',                  'How to Check E-Challan Online by CNIC',                     'vehicle'),
    _p('G5',  '/e-challan-check-vehicle-number/',           'How to Check E-Challan by Vehicle Number',                  'vehicle'),
    _p('G6',  '/pay-e-challan-online/',                     'How to Pay E-Challan Online',                               'vehicle'),
    _p('G7',  '/motorcycle-registration-check-punjab/',     'How to Check Motorcycle Registration Online',               'vehicle'),
    _p('G8',  '/vehicle-ownership-transfer-punjab/',        'How to Transfer Vehicle Ownership in Punjab',               'vehicle'),
    _p('G9',  '/new-vehicle-registration-punjab/',          'How to Apply for New Vehicle Registration',                 'vehicle'),
    _p('G10', '/vehicle-check-chassis-number/',             'How to Check Vehicle by Chassis Number',                    'vehicle'),
    _p('G11', '/vehicle-smart-card-punjab/',                'How to Get Smart Card for Vehicle – Punjab Excise',         'vehicle'),
    _p('G12', '/sindh-vehicle-verification/',               'How to Check Sindh Vehicle Registration Online',            'vehicle'),
    _p('G13', '/islamabad-vehicle-verification/',           'How to Check Islamabad Vehicle Registration',               'vehicle'),
    _p('G14', '/dispute-wrong-e-challan/',                  'How to Dispute Wrong E-Challan',                            'vehicle'),
    _p('G15', '/e-challan-karachi-check/',                  'How to Check E-Challan Karachi by Vehicle Number',          'vehicle'),
    _p('G16', '/what-is-mtmis/',                            'What is MTMIS – How Vehicle Verification Works',            'vehicle'),
    _p('G17', '/pay-token-tax-online-epay-punjab/',         'How to Pay Token Tax Online Through E-Pay Punjab',          'vehicle'),
    _p('G18', '/vehicles-registered-under-cnic/',           'How to Check All Vehicles Registered Under Your CNIC',      'vehicle'),

    # ---- 1J: Driving License / DLIMS (H1–H15) -------------------------------
    _p('H1',  '/driving-license-apply-online-punjab/',      'How to Apply for Driving License Online – DLIMS Punjab',    'driving'),
    _p('H2',  '/learner-driving-license-apply/',            'How to Apply for Learner Driving License',                  'driving'),
    _p('H3',  '/driving-license-renewal-online/',           'How to Renew Driving License Online – DLIMS',               'driving'),
    _p('H4',  '/driving-license-verification-cnic/',        'How to Verify Driving License by CNIC',                     'driving'),
    _p('H5',  '/e-license-download-dlims/',                 'How to Download E-License from DLIMS',                      'driving'),
    _p('H6',  '/international-driving-license-pakistan/',   'How to Apply for International Driving License',            'driving'),
    _p('H7',  '/bike-driving-license-punjab/',              'How to Apply for Bike Driving License in Punjab',           'driving'),
    _p('H8',  '/driving-license-test-questions/',           'Driving License Test Questions – Preparation Guide',        'driving'),
    _p('H9',  '/duplicate-driving-license/',                'How to Get Duplicate Driving License if Lost',              'driving'),
    _p('H10', '/learner-vs-regular-license/',               'Learner License vs Regular License – Difference',           'driving'),
    _p('H11', '/upgrade-driving-license-category/',         'How to Upgrade Driving License Category',                   'driving'),
    _p('H12', '/check-fake-driving-license/',               'How to Check Driving License Fake or Original',             'driving'),
    _p('H13', '/driving-license-islamabad/',                'How to Apply for Driving License in Islamabad',             'driving'),
    _p('H14', '/driving-license-sindh/',                    'How to Apply for Driving License in Sindh',                 'driving'),
    _p('H15', '/driving-license-documents-required/',       'Documents Required for Driving License',                    'driving'),

    # ---- 1K: Solar Energy (I1–I14) ------------------------------------------
    _p('I1',  '/net-metering-apply-pakistan/',              'How to Apply for Net Metering in Pakistan',                 'solar'),
    _p('I2',  '/how-net-metering-works/',                   'How Net Metering Works in Pakistan',                        'solar'),
    _p('I3',  '/how-many-solar-panels-needed/',             'How Many Solar Panels Do I Need for My Home',               'solar'),
    _p('I4',  '/on-grid-vs-off-grid-vs-hybrid-solar/',      'On-Grid vs Off-Grid vs Hybrid Solar System',                'solar'),
    _p('I5',  '/solar-panel-subsidy-punjab/',               'How to Apply for Solar Panel Subsidy in Punjab',            'solar'),
    _p('I6',  '/net-billing-vs-net-metering/',              'Net Billing vs Net Metering – Differences',                 'solar'),
    _p('I7',  '/choose-solar-inverter/',                    'How to Choose the Right Solar Inverter',                    'solar'),
    _p('I8',  '/mono-vs-poly-vs-ntype-solar-panels/',       'Monocrystalline vs Polycrystalline vs N-Type Explained',    'solar'),
    _p('I9',  '/solar-panel-warranty-pakistan/',            'How Solar Panel Warranty Works in Pakistan',                'solar'),
    _p('I10', '/clean-maintain-solar-panels/',              'How to Clean and Maintain Solar Panels',                    'solar'),
    _p('I11', '/roof-suitable-for-solar/',                  'How to Check if Your Roof is Suitable for Solar',           'solar'),
    _p('I12', '/solar-installation-mistakes/',              'Common Solar Installation Mistakes to Avoid',               'solar'),
    _p('I13', '/solar-installation-timeline/',              'How Long Does Solar Installation Take',                     'solar'),
    _p('I14', '/tier-1-solar-panel-brands-pakistan/',       'Tier 1 Solar Panel Brands in Pakistan – Comparison',        'solar'),

    # ---- 1L: PTA & Mobile (J1–J12) ------------------------------------------
    _p('J1',  '/register-phone-pta-dirbs/',                 'How to Register Mobile Phone with PTA – DIRBS Guide',       'pta'),
    _p('J2',  '/check-phone-pta-approved/',                 'How to Check if Phone is PTA Approved',                     'pta'),
    _p('J3',  '/how-to-check-imei-number/',                 'How to Check IMEI Number on Any Phone',                     'pta'),
    _p('J4',  '/pay-pta-tax-online/',                       'How to Pay PTA Tax Online – PSID Payment Guide',            'pta'),
    _p('J5',  '/pta-cnic-vs-passport-registration/',        'PTA CNIC vs Passport Registration – Which to Choose',       'pta'),
    _p('J6',  '/unblock-pta-blocked-phone/',                'How to Unblock PTA Blocked Phone',                          'pta'),
    _p('J7',  '/pta-60-day-deadline/',                      "What Happens if You Don't Register Phone in 60 Days",       'pta'),
    _p('J8',  '/register-dual-sim-phone-pta/',              'How to Register Dual SIM Phone with PTA',                   'pta'),
    _p('J9',  '/pta-status-check-8484-sms/',                'How to Check PTA Status by SMS (8484)',                     'pta'),
    _p('J10', '/dirbs-app-check-phone/',                    'How to Use DIRBS App to Check Phone Status',                'pta'),
    _p('J11', '/register-phone-from-abroad-pta/',           'How to Register Phone Bought from Abroad',                  'pta'),
    _p('J12', '/what-is-dirbs/',                            'What is DIRBS – Pakistan Phone Registration Explained',     'pta'),

    # ---- 1M: Tax & FBR (K1–K14) ---------------------------------------------
    _p('K1',  '/file-income-tax-return-online/',            'How to File Income Tax Return Online – IRIS Portal',        'tax'),
    _p('K2',  '/register-fbr-iris-portal/',                 'How to Register on FBR IRIS Portal',                        'tax'),
    _p('K3',  '/how-to-become-tax-filer/',                  'How to Become Tax Filer in Pakistan',                       'tax'),
    _p('K4',  '/fbr-active-taxpayer-list-check/',           'How to Check FBR Active Taxpayer List Status',              'tax'),
    _p('K5',  '/filer-vs-non-filer-pakistan/',              'Filer vs Non-Filer – Benefits and Differences',             'tax'),
    _p('K6',  '/get-ntn-number-pakistan/',                  'How to Get NTN Number in Pakistan',                         'tax'),
    _p('K7',  '/documents-required-tax-return/',            'Documents Required for Filing Tax Return',                  'tax'),
    _p('K8',  '/tax-asaan-app-guide/',                      'How to File Tax Return Using Tax Asaan App',                'tax'),
    _p('K9',  '/pay-income-tax-online/',                    'How to Pay Income Tax Online',                              'tax'),
    _p('K10', '/tax-deductions-allowed-pakistan/',          'What Deductions Are Allowed in Pakistan Income Tax',        'tax'),
    _p('K11', '/how-salary-tax-deducted/',                  'How Salary Tax is Deducted in Pakistan',                    'tax'),
    _p('K12', '/freelancer-tax-return-pakistan/',           'How to File Tax Return for Freelancers',                    'tax'),
    _p('K13', '/not-filing-tax-return-penalties/',          "What Happens if You Don't File Tax Return",                 'tax'),
    _p('K14', '/register-business-fbr-sales-tax/',          'How to Register Business with FBR for Sales Tax',           'tax'),

    # ---- 1N: Mobile Wallets (L1–L16) ----------------------------------------
    _p('L1',  '/open-jazzcash-account/',                    'How to Open JazzCash Account',                              'wallets'),
    _p('L2',  '/open-easypaisa-account/',                   'How to Open Easypaisa Account',                             'wallets'),
    _p('L3',  '/jazzcash-vs-easypaisa/',                    'JazzCash vs Easypaisa – Complete Comparison',               'wallets'),
    _p('L4',  '/jazzcash-to-bank-transfer/',                'How to Send Money from JazzCash to Bank Account',           'wallets'),
    _p('L5',  '/easypaisa-to-bank-transfer/',               'How to Send Money from Easypaisa to Bank Account',          'wallets'),
    _p('L6',  '/jazzcash-loan-apply/',                      'How to Apply for JazzCash Loan',                            'wallets'),
    _p('L7',  '/easypaisa-loan-apply/',                     'How to Apply for Easypaisa Loan',                           'wallets'),
    _p('L8',  '/pay-utility-bills-jazzcash/',               'How to Pay Utility Bills Through JazzCash',                 'wallets'),
    _p('L9',  '/pay-utility-bills-easypaisa/',              'How to Pay Utility Bills Through Easypaisa',                'wallets'),
    _p('L10', '/raast-instant-transfer/',                   'How to Use RAAST for Instant Bank Transfer',                'wallets'),
    _p('L11', '/link-bank-account-jazzcash/',               'How to Link Bank Account with JazzCash',                    'wallets'),
    _p('L12', '/link-bank-account-easypaisa/',              'How to Link Bank Account with Easypaisa',                   'wallets'),
    _p('L13', '/jazzcash-withdraw-without-atm/',            'How to Withdraw Money Without ATM Card',                    'wallets'),
    _p('L14', '/jazzcash-debit-card-online-shopping/',      'How to Enable JazzCash Debit Card for Online Shopping',     'wallets'),
    _p('L15', '/easypaisa-to-jazzcash-transfer/',           'How to Transfer Money from Easypaisa to JazzCash',          'wallets'),
    _p('L16', '/raast-id-register/',                        'What is RAAST ID and How to Register',                      'wallets'),

    # ---- 1O: Housing & Property (M1–M12) ------------------------------------
    _p('M1',  '/naya-pakistan-housing-scheme-apply/',       'How to Apply for Naya Pakistan Housing Scheme',             'housing'),
    _p('M2',  '/apni-chhat-apna-ghar-scheme/',              'How to Apply for Apni Chhat Apna Ghar Scheme',              'housing'),
    _p('M3',  '/land-record-online-punjab/',                'How to Check Land Record Online in Punjab – PLRA',          'housing'),
    _p('M4',  '/property-fard-online-check/',               'How to Check Property Fard Online',                         'housing'),
    _p('M5',  '/mera-ghar-mera-ashiana/',                   'How to Apply for Mera Ghar Mera Ashiana Scheme',            'housing'),
    _p('M6',  '/property-transfer-pakistan/',               'How to Transfer Property in Pakistan',                      'housing'),
    _p('M7',  '/government-housing-loan-apply/',            'How to Apply for Government Housing Loan',                  'housing'),
    _p('M8',  '/wasa-water-bill-online-check/',             'How to Check WASA Water Bill Online',                       'housing'),
    _p('M9',  '/property-transfer-documents/',              'Documents Required for Property Transfer',                  'housing'),
    _p('M10', '/verify-property-before-buying/',            'How to Verify Property Before Buying',                      'housing'),
    _p('M11', '/dc-rate-property-check/',                   'How to Check DC Rate of Property',                          'housing'),
    _p('M12', '/mutation-intiqal-apply/',                   'What is Mutation (Intiqal) and How to Apply',               'housing'),

    # ---- 1P: Calculators (N1–N40) -------------------------------------------
    _p('N1',  '/electricity-bill-calculator/',              'Electricity Bill Calculator Pakistan',                      'calculator', calc_id='electricity_bill'),
    _p('N2',  '/gas-bill-calculator/',                      'Gas Bill Calculator – SNGPL / SSGC',                        'calculator', calc_id='gas_bill'),
    _p('N3',  '/water-bill-calculator/',                    'Water Bill Calculator – WASA',                              'calculator', calc_id='water_bill'),
    _p('N4',  '/solar-savings-calculator/',                 'Solar Savings Calculator',                                  'calculator', calc_id='solar_savings'),
    _p('N5',  '/solar-panel-size-calculator/',              'Solar Panel Size Calculator',                               'calculator', calc_id='solar_size'),
    _p('N6',  '/electricity-unit-cost-calculator/',         'Electricity Unit Cost Calculator',                          'calculator', calc_id='unit_cost'),
    _p('N7',  '/ac-electricity-cost-calculator/',           'AC Electricity Cost Calculator',                            'calculator', calc_id='ac_cost'),
    _p('N8',  '/ups-battery-backup-calculator/',            'UPS Battery Backup Time Calculator',                        'calculator', calc_id='ups_backup'),
    _p('N9',  '/generator-fuel-cost-calculator/',           'Generator Fuel Cost Calculator',                            'calculator', calc_id='generator_fuel'),
    _p('N10', '/income-tax-calculator/',                    'Pakistan Income Tax Calculator',                            'calculator', calc_id='income_tax'),
    _p('N11', '/salary-tax-calculator/',                    'Salary Tax Calculator Pakistan',                            'calculator', calc_id='salary_tax'),
    _p('N12', '/pta-tax-calculator/',                       'PTA Tax Calculator – All Mobile Brands',                    'calculator', calc_id='pta_tax'),
    _p('N13', '/freelancer-tax-calculator/',                'Freelancer Tax Calculator Pakistan',                        'calculator', calc_id='freelancer_tax'),
    _p('N14', '/property-tax-calculator/',                  'Property Tax Calculator Pakistan',                          'calculator', calc_id='property_tax'),
    _p('N15', '/vehicle-token-tax-calculator/',             'Vehicle Token Tax Calculator Punjab',                       'calculator', calc_id='token_tax'),
    _p('N16', '/customs-duty-calculator/',                  'Customs Duty Calculator Pakistan',                          'calculator', calc_id='customs_duty'),
    _p('N17', '/zakat-calculator/',                         'Zakat Calculator',                                          'calculator', calc_id='zakat'),
    _p('N18', '/gold-zakat-calculator/',                    'Gold Zakat Calculator',                                     'calculator', calc_id='gold_zakat'),
    _p('N19', '/gratuity-calculator/',                      'Gratuity Calculator Pakistan',                              'calculator', calc_id='gratuity'),
    _p('N20', '/loan-emi-calculator/',                      'Loan EMI Calculator',                                       'calculator', calc_id='loan_emi'),
    _p('N21', '/car-loan-calculator/',                      'Car Loan Calculator Pakistan',                              'calculator', calc_id='car_loan'),
    _p('N22', '/markup-calculator/',                        'Markup Calculator',                                         'calculator', calc_id='markup'),
    _p('N23', '/fbr-penalty-calculator/',                   'FBR Late Filing Penalty Calculator',                        'calculator', calc_id='fbr_penalty'),
    _p('N24', '/withholding-tax-calculator/',               'Withholding Tax Calculator',                                'calculator', calc_id='withholding'),
    _p('N25', '/rental-income-tax-calculator/',             'Rental Income Tax Calculator',                              'calculator', calc_id='rental_tax'),
    _p('N26', '/cgpa-to-percentage-calculator/',            'CGPA to Percentage Calculator',                             'calculator', calc_id='cgpa_to_pct'),
    _p('N27', '/percentage-to-cgpa-calculator/',            'Percentage to CGPA Calculator',                             'calculator', calc_id='pct_to_cgpa'),
    _p('N28', '/gpa-calculator/',                           'GPA Calculator – 4.0 Scale',                                'calculator', calc_id='gpa'),
    _p('N29', '/marks-percentage-calculator/',              'Marks Percentage Calculator',                               'calculator', calc_id='marks_pct'),
    _p('N30', '/aggregate-calculator/',                     'Aggregate Calculator for University Admission',             'calculator', calc_id='aggregate'),
    _p('N31', '/mdcat-ecat-merit-calculator/',              'MDCAT / ECAT Merit Calculator',                             'calculator', calc_id='mdcat_ecat'),
    _p('N32', '/bmi-calculator/',                           'BMI Calculator',                                            'calculator', calc_id='bmi'),
    _p('N33', '/age-calculator/',                           'Age Calculator – Calculate Exact Age',                      'calculator', calc_id='age'),
    _p('N34', '/pregnancy-due-date-calculator/',            'Pregnancy Due Date Calculator',                             'calculator', calc_id='pregnancy'),
    _p('N35', '/water-intake-calculator/',                  'Water Intake Calculator',                                   'calculator', calc_id='water_intake'),
    _p('N36', '/percentage-calculator/',                    'Percentage Calculator',                                     'calculator', calc_id='percentage'),
    _p('N37', '/discount-calculator/',                      'Discount Calculator',                                       'calculator', calc_id='discount'),
    _p('N38', '/sqft-to-marla-converter/',                  'Square Feet to Marla Converter',                            'calculator', calc_id='sqft_marla'),
    _p('N39', '/marla-to-sqft-converter/',                  'Marla to Square Feet Converter',                            'calculator', calc_id='marla_sqft'),
    _p('N40', '/kanal-to-marla-converter/',                 'Kanal to Marla Converter',                                  'calculator', calc_id='kanal_marla'),

    # ---- 1Q: PBN Articles (P1–P24) ------------------------------------------
    _p('P1',  '/modern-vs-traditional-house-construction-pakistan/',   'Modern vs Traditional House Construction in Pakistan – Full Comparison',     'pbn'),
    _p('P2',  '/turnkey-house-construction-timeline-start-finish/',    'Complete Turnkey House Construction Timeline from Start to Finish',          'pbn'),
    _p('P3',  '/plumber-electrician-painter-rates-lahore/',            'Plumber Electrician Painter Rates in Lahore – Updated Guide',                'pbn'),
    _p('P4',  '/best-time-start-house-construction-pakistan/',         'Best Time of Year to Start House Construction in Pakistan',                  'pbn'),
    _p('P5',  '/features-look-for-buying-smartwatch-pakistan/',        'Top Features to Look For When Buying a Smartwatch in Pakistan',              'pbn'),
    _p('P6',  '/choose-right-charger-wattage-phone-model/',            'How to Choose the Right Charger Wattage for Your Phone Model',               'pbn'),
    _p('P7',  '/best-wireless-earbuds-calls-online-classes-pakistan/', 'Best Wireless Earbuds for Calls and Online Classes in Pakistan',             'pbn'),
    _p('P8',  '/mobile-accessories-gift-guide-tech-lovers-pakistan/',  'Mobile Accessories Gift Guide for Tech Lovers in Pakistan',                  'pbn'),
    _p('P9',  '/spot-fake-freshlook-contact-lenses-pakistan/',         'How to Spot Fake FreshLook Contact Lenses in Pakistan',                      'pbn'),
    _p('P10', '/dahab-lenses-men-natural-looking-colors/',             'Dahab Lenses for Men – Most Natural Looking Colors',                         'pbn'),
    _p('P11', '/read-eye-prescription-toric-lenses-pakistan/',         'How to Read Your Eye Prescription for Toric Lenses in Pakistan',             'pbn'),
    _p('P12', '/know-contact-lens-size-without-doctor/',               'How to Know Your Contact Lens Size Without Going to a Doctor',               'pbn'),
    _p('P13', '/best-perfume-gifts-women-pakistan-under-3000/',        'Best Perfume Gifts for Women in Pakistan Under 3000 PKR',                    'pbn'),
    _p('P14', '/best-perfumes-gift-pakistan-top-sellers/',             'Best Perfumes to Gift Someone in Pakistan – Top Seller Picks',               'pbn'),
    _p('P15', '/bakhoor-vs-incense-vs-scented-candles/',               'Bakhoor vs Incense Sticks vs Scented Candles – Which Is Best',               'pbn'),
    _p('P16', '/best-perfumes-pakistani-weather-lifestyle/',           'Best Perfumes for Pakistani Weather and Lifestyle',                          'pbn'),
    _p('P17', '/best-dog-food-german-shepherd-pakistan/',              'Best Dog Food for German Shepherd in Pakistan',                              'pbn'),
    _p('P18', '/dog-leash-collar-guide-pakistani-pet-owners/',         'Dog Leash and Collar Guide for Pakistani Pet Owners',                        'pbn'),
    _p('P19', '/tick-flea-treatment-cats-dogs-pakistan/',              'Tick and Flea Treatment for Cats and Dogs in Pakistani Climate',             'pbn'),
    _p('P20', '/pet-parenting-mistakes-first-time-owners-pakistan/',   'Pet Parenting Mistakes First Time Owners Make in Pakistan',                  'pbn'),
    _p('P21', '/tablet-pos-vs-desktop-pos-pakistani-shops/',           'Tablet POS vs Desktop POS — Which Is Better for Pakistani Shops',            'pbn'),
    _p('P22', '/guide-choosing-hrms-software-pakistani-businesses/',   'Complete Guide to Choosing HRMS Software for Pakistani Businesses',          'pbn'),
    _p('P23', '/pakistani-b2b-companies-crm-manage-sales-cycles/',     'How Pakistani B2B Companies Use CRM to Manage Long Sales Cycles',            'pbn'),
    _p('P24', '/software-implementation-checklist-pakistani-business/','Software Implementation Checklist for Pakistani Business Owners',            'pbn'),
])


# =============================================================================
# PBN BACKLINKS — exactly ONE per article. Audit will verify.
# =============================================================================

PBN_BACKLINKS = {
    'P1':  {'anchor': 'house construction company Lahore',  'url': 'https://www.pillarstone.pk/residential-construction-lahore/',         'type': 'keyword'},
    'P2':  {'anchor': 'get a quote',                         'url': 'https://www.pillarstone.pk/turnkey-house-construction-lahore/',      'type': 'generic'},
    'P3':  {'anchor': 'explore services',                    'url': 'https://www.pillarstone.pk/labour-rate-construction-lahore/',       'type': 'generic'},
    'P4':  {'anchor': 'Pillarstone.pk',                      'url': 'https://www.pillarstone.pk/',                                       'type': 'generic'},
    'P5':  {'anchor': 'best smartwatch price in Pakistan',   'url': 'https://advancestore.pk/collections/smart-watches/',                'type': 'keyword'},
    'P6':  {'anchor': 'order now',                           'url': 'https://advancestore.pk/collections/mobile-chargers/',              'type': 'generic'},
    'P7':  {'anchor': 'find products',                       'url': 'https://advancestore.pk/collections/wireless-earbuds/',             'type': 'generic'},
    'P8':  {'anchor': 'AdvanceStore.pk',                     'url': 'https://advancestore.pk/shop/',                                     'type': 'generic'},
    'P9':  {'anchor': 'FreshLook lenses price Pakistan',     'url': 'https://contactlens.pk/freshlook/',                                 'type': 'keyword'},
    'P10': {'anchor': 'see options',                         'url': 'https://contactlens.pk/dahab-contact-lenses/',                      'type': 'generic'},
    'P11': {'anchor': 'find lenses',                         'url': 'https://contactlens.pk/toric-lenses/',                              'type': 'generic'},
    'P12': {'anchor': 'Contact Lens PK',                     'url': 'https://contactlens.pk/shop/',                                      'type': 'generic'},
    'P13': {'anchor': 'perfume for women online Pakistan',   'url': 'https://www.houseofmusk.pk/en/perfumes/perfumes-for-women/',        'type': 'keyword'},
    'P14': {'anchor': 'check it out',                        'url': 'https://www.houseofmusk.pk/en/best-sellers/',                       'type': 'generic'},
    'P15': {'anchor': 'visit store',                         'url': 'https://www.houseofmusk.pk/en/bukhoor-and-mamool/',                 'type': 'generic'},
    'P16': {'anchor': 'HouseOfMusk.pk',                      'url': 'https://www.houseofmusk.pk/en/',                                    'type': 'generic'},
    'P17': {'anchor': 'buy dog food online Pakistan',        'url': 'https://purr.pk/product-category/dog-food/',                        'type': 'keyword'},
    'P18': {'anchor': 'see options',                         'url': 'https://purr.pk/product-category/pet-accessories/',                 'type': 'generic'},
    'P19': {'anchor': 'visit store',                         'url': 'https://purr.pk/product-category/pet-healthcare-medicine/',         'type': 'generic'},
    'P20': {'anchor': 'Purr Pet Store',                      'url': 'https://purr.pk/',                                                  'type': 'generic'},
    'P21': {'anchor': 'point of sale software Pakistan',     'url': 'https://intellisofterp.com/services/pos-software-pakistan',         'type': 'keyword'},
    'P22': {'anchor': 'get started',                         'url': 'https://intellisofterp.com/services/hr-software-pakistan',          'type': 'generic'},
    'P23': {'anchor': 'see pricing',                         'url': 'https://intellisofterp.com/services/crm-software-pakistan',         'type': 'generic'},
    'P24': {'anchor': 'IntelliSoftERP.com',                  'url': 'https://intellisofterp.com/',                                       'type': 'generic'},
}


# =============================================================================
# NAVIGATION STRUCTURE — for the global site header
# =============================================================================

NAV_PRIMARY = [
    {
        'label': 'Telecom',
        'children': [
            {'label': 'Jazz Packages',       'slug': '/jazz-internet-packages/'},
            {'label': 'Telenor Packages',    'slug': '/telenor-internet-packages/'},
            {'label': 'Ufone Packages',      'slug': '/ufone-internet-packages/'},
            {'label': 'Zong Packages',       'slug': '/zong-internet-packages/'},
            {'label': 'PTCL Internet',       'slug': '/ptcl-internet-packages/'},
            {'label': 'StormFibre',          'slug': '/stormfibre-internet-packages/'},
        ],
    },
    {
        'label': 'Bills',
        'children': [
            {'label': 'LESCO',               'slug': '/lesco-bill-online-check/'},
            {'label': 'MEPCO',               'slug': '/mepco-bill-online-check/'},
            {'label': 'K-Electric',          'slug': '/k-electric-bill-online-check/'},
            {'label': 'SNGPL Gas',           'slug': '/sngpl-bill-online-check/'},
            {'label': 'SSGC Gas',            'slug': '/ssgc-bill-online-check/'},
            {'label': 'WASA Water',          'slug': '/wasa-water-bill-online-check/'},
        ],
    },
    {
        'label': 'Schemes',
        'children': [
            {'label': 'All CM Punjab',       'slug': '/all-cm-punjab-schemes/'},
            {'label': 'Laptop Scheme',       'slug': '/cm-punjab-laptop-scheme-apply-online/'},
            {'label': 'Honhaar Scholarship', 'slug': '/honhaar-scholarship-apply-online/'},
            {'label': 'BISP 8171',           'slug': '/bisp-eligibility-check-8171/'},
            {'label': 'Ehsaas Program',     'slug': '/ehsaas-program-eligibility-check/'},
        ],
    },
    {
        'label': 'ID & Travel',
        'children': [
            {'label': 'New CNIC',            'slug': '/new-cnic-apply-documents/'},
            {'label': 'CNIC Renewal',        'slug': '/cnic-renewal-online-nadra/'},
            {'label': 'B-Form',              'slug': '/b-form-online-apply/'},
            {'label': 'Passport Renewal',    'slug': '/passport-renewal-online-pakistan/'},
            {'label': 'E-Passport',          'slug': '/e-passport-pakistan-apply/'},
            {'label': 'NICOP',               'slug': '/nicop-apply-overseas-pakistanis/'},
        ],
    },
    {
        'label': 'Vehicle',
        'children': [
            {'label': 'MTMIS Verification',  'slug': '/mtmis-vehicle-verification-punjab/'},
            {'label': 'Token Tax',           'slug': '/token-tax-check-online-punjab/'},
            {'label': 'E-Challan',           'slug': '/e-challan-check-by-cnic/'},
            {'label': 'Driving License',     'slug': '/driving-license-apply-online-punjab/'},
            {'label': 'Learner License',     'slug': '/learner-driving-license-apply/'},
        ],
    },
    {
        'label': 'Money',
        'children': [
            {'label': 'File Tax Return',     'slug': '/file-income-tax-return-online/'},
            {'label': 'Become Filer',        'slug': '/how-to-become-tax-filer/'},
            {'label': 'JazzCash',            'slug': '/open-jazzcash-account/'},
            {'label': 'Easypaisa',           'slug': '/open-easypaisa-account/'},
            {'label': 'RAAST',               'slug': '/raast-instant-transfer/'},
        ],
    },
    {
        'label': 'Tools',
        'children': [
            {'label': 'Electricity Bill',    'slug': '/electricity-bill-calculator/'},
            {'label': 'Income Tax',          'slug': '/income-tax-calculator/'},
            {'label': 'PTA Tax',             'slug': '/pta-tax-calculator/'},
            {'label': 'Solar Savings',       'slug': '/solar-savings-calculator/'},
            {'label': 'Loan EMI',            'slug': '/loan-emi-calculator/'},
            {'label': 'Zakat',               'slug': '/zakat-calculator/'},
        ],
    },
]

NAV_FOOTER_GROUPS = [
    {'label': 'Telecom',         'pid_prefix': 'T'},
    {'label': 'CM Punjab',       'pid_prefix': 'A'},
    {'label': 'BISP / Ehsaas',   'pid_prefix': 'B'},
    {'label': 'Electricity',     'pid_prefix': 'C'},
    {'label': 'Gas',             'pid_prefix': 'D'},
    {'label': 'NADRA',           'pid_prefix': 'E'},
    {'label': 'Passport',        'pid_prefix': 'F'},
    {'label': 'Vehicle',         'pid_prefix': 'G'},
    {'label': 'Driving',         'pid_prefix': 'H'},
    {'label': 'Solar',           'pid_prefix': 'I'},
    {'label': 'PTA',             'pid_prefix': 'J'},
    {'label': 'Tax & FBR',       'pid_prefix': 'K'},
    {'label': 'Wallets',         'pid_prefix': 'L'},
    {'label': 'Housing',         'pid_prefix': 'M'},
    {'label': 'Calculators',     'pid_prefix': 'N'},
]


# =============================================================================
# CROSS-CATEGORY LINK MAP — feeds the interlinking module (Run 2.1+)
#
# Per the master prompt SECTION 2: every page gets contextual links to OTHER
# categories. The map below declares affinity between categories so the
# interlinker can pick natural cross-links per page.
# =============================================================================

CROSS_CATEGORY_AFFINITY = {
    'telecom':     ['calculator', 'wallets'],
    'bisp':        ['wallets', 'nadra', 'calculator'],
    'electricity': ['calculator', 'solar', 'wallets'],
    'gas':         ['calculator', 'wallets', 'housing'],
    'nadra':       ['passport', 'bisp', 'tax'],
    'passport':    ['nadra'],
    'vehicle':     ['driving', 'calculator', 'tax'],
    'driving':     ['vehicle', 'nadra'],
    'solar':       ['electricity', 'calculator', 'housing'],
    'pta':         ['calculator', 'telecom'],
    'tax':         ['calculator', 'wallets', 'nadra'],
    'wallets':     ['bisp', 'electricity', 'gas'],
    'housing':     ['calculator', 'tax', 'gas'],
    'calculator':  ['electricity', 'tax', 'solar', 'housing'],
    'pbn':         ['telecom', 'calculator'],   # PBN articles also link to 2-3 evergreen pages
}

ANCHOR_VARIANTS_PER_PAGE = 4   # min variants to generate when this page is linked to


# =============================================================================
# STORMFIBRE PACKAGE DATA — exact figures for T18, per SECTION 3 of master prompt
# =============================================================================

STORMFIBRE_PACKAGES = [
    {'name': 'Triple Hurricane Promo 2.0', 'dl_mbps': 1000, 'ul_mbps': 115, 'install': 11499, 'monthly': 9999, 'wifi_ap': 4700},
    {'name': 'Triple Tornado Promo',       'dl_mbps':   50, 'ul_mbps':  70, 'install': 11499, 'monthly': 5999, 'wifi_ap': 4700},
    {'name': 'Triple Thunder Promo 2.0',   'dl_mbps':   30, 'ul_mbps':  50, 'install':  7999, 'monthly': 3999, 'wifi_ap': 4700},
    {'name': 'Triple Blizzard Promo',      'dl_mbps':   20, 'ul_mbps':  40, 'install':  6999, 'monthly': 2999, 'wifi_ap': 4700},
    {'name': 'Triple Typhoon Promo 2.0',   'dl_mbps':   10, 'ul_mbps':  25, 'install':  9999, 'monthly': 1999, 'wifi_ap': 4700},
]
STORMFIBRE_NOTE = 'All Triple Play (Internet + TV + Phone). Validity: One Month. Prices w/o tax. Verify current rates on the StormFibre website.'


# =============================================================================
# WORD COUNT BANDS BY CATEGORY — enforced by audit
# =============================================================================

WORD_COUNTS = {
    'telecom':     (1500, 2500),
    'cm_punjab':   (1200, 2000),
    'bisp':        (1200, 2000),
    'electricity': (1000, 1500),
    'gas':         (1000, 1500),
    'nadra':       (1200, 2000),
    'passport':    (1200, 2000),
    'vehicle':     (1200, 2000),
    'driving':     (1200, 2000),
    'solar':       (1100, 1800),
    'pta':         (1100, 1800),
    'tax':         (1200, 2000),
    'wallets':     (1100, 1800),
    'housing':     (1100, 1800),
    'calculator':  ( 800, 1200),
    'pbn':         ( 800, 1200),
    'homepage':    ( 600,  900),
}


# =============================================================================
# UNIQUENESS-AUDIT THRESHOLDS — per master prompt Constitution rule 4
# =============================================================================

AUDIT_THRESHOLDS = {
    'max_pages_per_long_paragraph': 2,         # >150 chars body paragraph on >2 pages = FAIL
    'max_pages_per_short_paragraph': 2,        # >80 chars (per LESSON-8) on >2 pages = ALERT
    'max_pages_per_faq_answer': 2,             # FAQ answer on >2 pages = FAIL (verbatim)
    'max_pages_per_h2_sequence': 2,            # same H2 wording on >2 pages = FAIL
    'min_word_count_floor': 600,               # any page under this = FAIL
    'forbidden_phrases': [
        "in today's fast-paced world",
        "when it comes to",
        "look no further",
        "nestled in",
        "boasts",
        "without further ado",
        "it's worth noting that",
        "in our experience",
    ],
    'forbidden_html': [
        '<form',                               # no forms anywhere
        'aggregateRating',                     # banned schema
        '"@type": "Review"',                   # banned schema
        '"@type":"Review"',
        '"@type": "HowTo"',                    # banned schema
        '"@type":"HowTo"',
    ],
}


# =============================================================================
# CONVENIENCE HELPERS
# =============================================================================

def pages_in_category(category):
    """Return list of PIDs in a given category, in definition order."""
    return [pid for pid, data in PAGES.items() if data.get('category') == category]


def pages_by_prefix(prefix):
    """Return list of PIDs matching a PID prefix (e.g., 'T' -> all telecom)."""
    return [pid for pid in PAGES if pid.startswith(prefix) and pid not in ('HOME', 'NOTFOUND')]


def get_page(pid):
    """Get page dict by PID, with assertion that PID exists."""
    assert pid in PAGES, f"Unknown PID: {pid}"
    return PAGES[pid]


def get_url(pid):
    """Return clean URL (with trailing slash, no .html) for a PID."""
    page = get_page(pid)
    slug = page['slug']
    if slug == '/404.html':
        return '/404.html'   # special case, not in sitemap
    return slug


def get_canonical(pid):
    """Return absolute canonical URL for a PID."""
    return SITE['base_url'] + get_url(pid)


def sitemap_pids():
    """Return list of PIDs that should appear in sitemap.xml."""
    return [pid for pid, data in PAGES.items() if data.get('in_sitemap', True) and not data.get('is_404')]


def total_indexable_pages():
    return len(sitemap_pids())


# =============================================================================
# SELF-TEST — runs when module is imported, catches gross errors early
# =============================================================================

def _self_test():
    # All slugs must be unique
    slugs = [data['slug'] for data in PAGES.values()]
    assert len(slugs) == len(set(slugs)), f"Duplicate slugs found in PAGES"

    # All non-404 slugs must end with /
    for pid, data in PAGES.items():
        if data.get('is_404'):
            continue
        assert data['slug'].endswith('/'), f"Slug for {pid} doesn't end with /: {data['slug']}"

    # All H1s must be non-empty and unique
    h1s = [data['h1'] for data in PAGES.values()]
    assert len(h1s) == len(set(h1s)), f"Duplicate H1s found in PAGES"
    for pid, data in PAGES.items():
        assert data['h1'].strip(), f"Empty H1 for {pid}"

    # All categories used in PAGES must be defined in CATEGORIES
    used_cats = {data['category'] for data in PAGES.values()}
    defined_cats = set(CATEGORIES.keys())
    missing = used_cats - defined_cats
    assert not missing, f"Categories used in PAGES but not defined: {missing}"

    # Every PBN article must have a backlink mapping
    pbn_pids = [pid for pid in PAGES if pid.startswith('P')]
    for pid in pbn_pids:
        assert pid in PBN_BACKLINKS, f"PBN page {pid} has no backlink mapping"

    # Every backlink mapping must have an anchor, url, and type
    for pid, link in PBN_BACKLINKS.items():
        assert 'anchor' in link and link['anchor'].strip()
        assert 'url' in link and link['url'].startswith('https://')
        assert link['type'] in ('keyword', 'generic')


_self_test()


# =============================================================================
# PUBLIC SUMMARY (for build.py to report)
# =============================================================================

if __name__ == '__main__':
    from collections import Counter
    print(f"Site: {SITE['name']} ({SITE['domain']})")
    print(f"Design: {SITE['design_direction']}")
    print(f"Content DNA: {SITE['content_dna']}")
    print(f"Total PAGES: {len(PAGES)}")
    print(f"In sitemap: {total_indexable_pages()}")
    cat_counts = Counter(data['category'] for data in PAGES.values())
    print("\nPages by category:")
    for cat, info in CATEGORIES.items():
        n = cat_counts.get(cat, 0)
        print(f"  {cat:14s}  {info['label']:25s}  {n:3d}")
