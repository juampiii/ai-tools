from devflow.shared.html_text import html_to_text


def test_html_to_text_keeps_paragraphs_and_list_items_on_their_own_lines():
    html = "<div><p>Two  people&nbsp;share</p><ul><li>recipes</li><li>a <b>menu</b></li></ul></div>"

    assert html_to_text(html) == "Two people share\n- recipes\n- a menu"


def test_html_to_text_leaves_plain_text_and_markdown_untouched():
    assert html_to_text("  Stock < 5 and\n- a list  ") == "Stock < 5 and\n- a list"
