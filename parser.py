import re

def extract_text(html):
    if not html:
        return ""

    # remove script/style
    html = re.sub(r"<script.*?>.*?</script>", " ", html, flags=re.DOTALL)
    html = re.sub(r"<style.*?>.*?</style>", " ", html, flags=re.DOTALL)

    # remove tags
    text = re.sub(r"<[^>]+>", " ", html)

    # clean text
    text = text.lower()
    text = re.sub(r"[^\w\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()

    return text