import pytest

from feishu_docx.utils.render_table import convert_to_markdown, render_table_markdown


@pytest.mark.parametrize("newline", ["\r\n", "\r", "\n"])
def test_markdown_cell_line_endings(newline: str) -> None:
    value = f"A|B{newline}C"
    expected = ["| Value |", "| --- |", r"| A\|B<br>C |"]
    grid = [[("Value", 1, 1)], [(value, 1, 1)]]

    assert render_table_markdown(grid, 2, 1).splitlines() == expected
    assert convert_to_markdown([["Value"], [value]]).splitlines() == expected
