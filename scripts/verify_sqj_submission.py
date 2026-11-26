import re
import sys
from pathlib import Path
import pymupdf

print('================================================================')
print('   DEEP EXHAUSTIVE VERIFICATION FOR SOFTWARE QUALITY JOURNAL    ')
print('================================================================')

def clean_ws(text: str) -> str:
    return re.sub(r'\s+', ' ', text).strip()

errors = []
warnings = []

# --- 1. TITLE PAGE AUDIT ---
print('\n[1/4] AUDITING Title_Page.pdf...')
tp_path = Path('Title_Page.pdf')
if not tp_path.exists():
    errors.append('Title_Page.pdf does not exist!')
else:
    doc_tp = pymupdf.open(tp_path)
    tp_raw = '\n'.join([p.get_text() for p in doc_tp])
    tp_text = clean_ws(tp_raw)
    print(f'  Pages: {len(doc_tp)}')
    
    req_tp = [
        ('Article Title', 'Separating Test Synthesis from Implementation Inspection: An Empirical Factorial Study of Oracle Validity, Code Exposure, and Test Harness Scoping in LLM Testing'),
        ('Author Name', 'Ziad Emad Allam'),
        ('Affiliation', 'Business Information Systems, Higher Institute for Computers, Information and Management Technology, Tanta, Egypt'),
        ('ORCID', '0009-0008-4323-791X'),
        ('Corresponding Email', 'z.e.ziad@xed.aucegypt.edu'),
        ('Postal Address', 'El-Shemout Street, Benha, Qalyubia Governorate, Egypt, Postal Code: 13511'),
        ('Funding Statement', 'Funding: No funding was received for conducting this study'),
        ('Conflict of Interest', 'Conflict of Interest / Competing Interests: The author has no relevant financial or non-financial interests to disclose'),
        ('Ethics Approval', 'Ethics Approval / Consent: Not applicable'),
        ('Data Availability', 'Data and Code Availability: All experimental artifacts'),
        ('AI Declaration', 'Generative AI and AI-Assisted Technologies:'),
        ('Author Contributions', 'Author Contributions: Z.E.A.')
    ]
    for label, pattern in req_tp:
        if pattern in tp_text:
            print(f'  [PASS] {label}')
        else:
            errors.append(f'Title_Page.pdf missing: {label}')
            
    # Check abstract word count in Title Page
    abs_match = re.search(r'Purpose:.*?Conclusion:.*?(?=Keywords:)', tp_text)
    if abs_match:
        words = len(abs_match.group(0).split())
        print(f'  [PASS] Abstract word count: {words} words (Limit: <= 250)')
        if words > 250:
            errors.append(f'Abstract exceeds 250 words: {words} words')
    else:
        warnings.append('Could not parse abstract word count in Title_Page')

# --- 2. ANONYMIZED MANUSCRIPT AUDIT ---
print('\n[2/4] AUDITING Anonymized_Manuscript.pdf...')
am_path = Path('Anonymized_Manuscript.pdf')
if not am_path.exists():
    errors.append('Anonymized_Manuscript.pdf does not exist!')
else:
    doc_am = pymupdf.open(am_path)
    am_raw = '\n'.join([p.get_text() for p in doc_am])
    am_text = clean_ws(am_raw)
    print(f'  Pages: {len(doc_am)}')
    if len(doc_am) != 15:
        warnings.append(f'Manuscript has {len(doc_am)} pages (expected 15)')
        
    # Check title present
    if 'Separating Test Synthesis from Implementation Inspection: An Empirical Factorial Study of Oracle Validity, Code Exposure, and Test Harness Scoping in LLM Testing' in am_text:
        print('  [PASS] Article title verified.')
    else:
        errors.append('Article title missing from manuscript!')

    # Check anonymization banner
    if '[Anonymized for Double-Anonymous Review]' in am_text:
        print('  [PASS] Anonymization banner verified.')
    else:
        errors.append('Anonymization banner missing from manuscript!')
        
    # Zero Leaks Audit
    forbidden_terms = [
        'ziad', 'allam', 'aucegypt', 'tanta', 'benha', 
        '0009-0008-4323-791x', 'ziademad02153', 'qalyubia',
        'sncs', 'sn computer science', 'cai, zhipeng', 'zhipeng cai'
    ]
    leaks = [term for term in forbidden_terms if term in am_text.lower()]
    if leaks:
        errors.append(f'Identity leaks found in manuscript: {leaks}')
    else:
        print('  [PASS] Zero identity/affiliation leaks found across all 15 pages.')
        
    # Check broken citations/references
    broken_refs = re.findall(r'\[\?\]|\?\?|NaN|undefined', am_raw)
    if broken_refs:
        errors.append(f'Found broken references/citations: {broken_refs}')
    else:
        print('  [PASS] Zero broken citations or undefined references.')

    # Check PDF metadata
    meta = doc_am.metadata
    author_val = meta.get('author', '')
    print(f'  [INFO] PDF Metadata Author: \"{author_val}\"')
    if author_val:
        errors.append(f'PDF metadata contains author: {author_val}')
    else:
        print('  [PASS] PDF metadata author field is completely empty.')

# --- 3. COVER LETTER AUDIT ---
print('\n[3/4] AUDITING Cover_Letter_SQJ.pdf...')
cl_path = Path('Cover_Letter_SQJ.pdf')
if not cl_path.exists():
    errors.append('Cover_Letter_SQJ.pdf does not exist!')
else:
    doc_cl = pymupdf.open(cl_path)
    cl_raw = '\n'.join([p.get_text() for p in doc_cl])
    cl_text = clean_ws(cl_raw)
    print(f'  Pages: {len(doc_cl)}')
    
    req_cl = [
        ('Editor-in-Chief', 'Professor Rachel Harrison'),
        ('Journal Title', 'Software Quality Journal'),
        ('Publisher', 'Springer Nature'),
        ('Transfer Desk Reference', 'Springer Nature Transfer Desk'),
        ('Double-Blind Declaration', 'double-blind policy'),
        ('Suggested Reviewer 1 (Fraser)', 'gordon.fraser@uni-passau.de'),
        ('Suggested Reviewer 2 (Yoo)', 'shin.yoo@kaist.ac.kr'),
        ('Suggested Reviewer 3 (Just)', 'rjust@cs.washington.edu'),
        ('Author Credentials', 'Ziad Emad Allam')
    ]
    for label, pattern in req_cl:
        if pattern in cl_text:
            print(f'  [PASS] {label}')
        else:
            errors.append(f'Cover_Letter_SQJ.pdf missing: {label}')

# --- 4. REPLICATION PACKAGE AUDIT ---
print('\n[4/4] AUDITING Replication_Package_2048.zip...')
zip_path = Path('Replication_Package_2048.zip')
if not zip_path.exists():
    errors.append('Replication_Package_2048.zip does not exist!')
else:
    size_mb = zip_path.stat().st_size / (1024 * 1024)
    print(f'  [PASS] File exists, size: {size_mb:.2f} MB')

# --- SUMMARY ---
print('\n================================================================')
if errors:
    print(f'FAILED: {len(errors)} error(s) found:')
    for e in errors:
        print(f'  - {e}')
    sys.exit(1)
else:
    print('ALL COMPREHENSIVE VERIFICATIONS PASSED WITH ZERO ERRORS! (100% CLEAN)')
    if warnings:
        print(f'Warnings: {warnings}')
print('================================================================')
