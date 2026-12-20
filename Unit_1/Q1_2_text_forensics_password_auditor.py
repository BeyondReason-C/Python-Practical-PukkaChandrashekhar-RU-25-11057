# Name      : Pukka Chandrashekhar
# Roll No.  : RU-25-11057 (ERP ID)
# Unit      : Unit 1 - Python Fundamentals, Strings & Tuples
# Question  : 1.2 - Text Forensics & Password Policy Auditor
"""
Analyses a multi-word paragraph (counts, character breakdown, palindrome
words, reversed words, masked preview) and audits a candidate password
against 5 security rules, giving a strength score out of 5.
Uses string slicing and built-in string methods.
"""

PUNCTUATION = ".,!?;:'\"()[]{}-"


def clean_word(word):
    """Strip surrounding punctuation from a word."""
    return word.strip(PUNCTUATION)


def count_sentences(text):
    """Treat '.', '!' and '?' as sentence terminators."""
    normalised = text.replace("!", ".").replace("?", ".")
    parts = [p.strip() for p in normalised.split(".")]
    return len([p for p in parts if p])


def character_breakdown(text):
    upper = lower = digits = spaces = special = 0
    for ch in text:
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1
        elif ch.isdigit():
            digits += 1
        elif ch.isspace():
            spaces += 1
        else:
            special += 1
    return upper, lower, digits, special, spaces


def find_palindromes(words):
    found = []
    for w in words:
        w = clean_word(w).lower()
        if len(w) > 1 and w == w[::-1] and w not in found:   # slicing to reverse
            found.append(w)
    return found


def mask_email(token):
    local, domain = token.split("@", 1)
    if len(local) <= 2:
        masked = local[0] + "*"
    else:
        masked = local[0] + "*" * (len(local) - 2) + local[-1]
    return masked + "@" + domain


def mask_phone(digits):
    return "*" * (len(digits) - 4) + digits[-4:]           # show last 4 digits only


def masked_preview(text):
    """Mask e-mail addresses and phone numbers (10+ digits) found in the text."""
    out = []
    for token in text.split():
        core = token.strip(",;:!?().\"'")
        if not core:
            out.append(token)
            continue
        start = token.find(core)
        prefix, suffix = token[:start], token[start + len(core):]
        digits_only = core.replace("+", "").replace("-", "")
        if "@" in core and "." in core.split("@", 1)[1]:
            out.append(prefix + mask_email(core) + suffix)
        elif digits_only.isdigit() and len(digits_only) >= 10:
            out.append(prefix + mask_phone(digits_only) + suffix)
        else:
            out.append(token)
    return " ".join(out)


def audit_password(password):
    rules = [
        ("Length is at least 10 characters", len(password) >= 10),
        ("Contains both upper and lower case letters",
         any(c.isupper() for c in password) and any(c.islower() for c in password)),
        ("Contains at least one digit", any(c.isdigit() for c in password)),
        ("Contains at least one symbol", any(not c.isalnum() and not c.isspace() for c in password)),
        ("Contains no spaces", " " not in password),
    ]
    score = sum(1 for _, ok in rules if ok)
    return rules, score


def strength_label(score):
    if score == 5:
        return "VERY STRONG"
    if score == 4:
        return "STRONG"
    if score == 3:
        return "MODERATE"
    if score >= 1:
        return "WEAK"
    return "VERY WEAK"


def main():
    print("=" * 62)
    print("      TEXT FORENSICS & PASSWORD POLICY AUDITOR")
    print("=" * 62)

    paragraph = ""
    while not paragraph.strip():
        paragraph = input("Enter a multi-word paragraph:\n> ")
        if len(paragraph.split()) < 2:
            print("  Please enter at least two words.")
            paragraph = ""
    password = input("Enter a candidate password to audit: ")
    extra_email = input("Optional - enter an e-mail to mask (or press Enter): ").strip()
    extra_phone = input("Optional - enter a phone number to mask (or press Enter): ").strip()

    words = paragraph.split()
    clean_words = [clean_word(w) for w in words if clean_word(w)]
    upper, lower, digits, special, spaces = character_breakdown(paragraph)

    print("\n" + "-" * 62)
    print("  TEXT REPORT")
    print("-" * 62)
    print(f"  Word count        : {len(words)}")
    print(f"  Sentence count    : {count_sentences(paragraph)}")
    print(f"  Total characters  : {len(paragraph)}")
    print(f"  Uppercase letters : {upper}")
    print(f"  Lowercase letters : {lower}")
    print(f"  Digits            : {digits}")
    print(f"  Special symbols   : {special}")
    print(f"  Spaces            : {spaces}")
    print(f"  Longest word      : {max(clean_words, key=len)}")
    print(f"  Title-case form   : {paragraph.title()}")
    print(f"  Palindrome words  : {find_palindromes(words) or 'None found'}")
    print(f"  Reversed words    : {' '.join(w[::-1] for w in words)}")
    print(f"  Reversed order    : {' '.join(words[::-1])}")
    print(f"  Masked preview    : {masked_preview(paragraph)}")
    if extra_email and "@" in extra_email:
        print(f"  Masked e-mail     : {mask_email(extra_email)}")
    if extra_phone.replace("+", "").replace("-", "").isdigit() and len(extra_phone) >= 6:
        print(f"  Masked phone      : {mask_phone(extra_phone.replace('-', ''))}")

    rules, score = audit_password(password)
    print("\n" + "-" * 62)
    print("  PASSWORD POLICY AUDIT")
    print("-" * 62)
    print(f"  Password (masked) : {password[:1] + '*' * max(len(password) - 2, 0) + password[-1:] if len(password) > 1 else '*'}")
    for text, ok in rules:
        print(f"  [{'PASS' if ok else 'FAIL'}] {text}")
    print(f"\n  Strength score    : {score} / 5  ({'#' * score}{'.' * (5 - score)})  -> {strength_label(score)}")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\n  Program terminated.")
