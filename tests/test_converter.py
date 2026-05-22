import unittest

from markdown_unicode import ConversionError, convert


class ConverterTests(unittest.TestCase):
    def test_bold_asterisks(self):
        self.assertEqual(convert("**Hello World**"), "𝗛𝗲𝗹𝗹𝗼 𝗪𝗼𝗿𝗹𝗱")

    def test_bold_underscores(self):
        self.assertEqual(convert("__Hello 123__"), "𝗛𝗲𝗹𝗹𝗼 𝟭𝟮𝟯")

    def test_italic_asterisks(self):
        self.assertEqual(convert("*Hello World*"), "𝘏𝘦𝘭𝘭𝘰 𝘞𝘰𝘳𝘭𝘥")

    def test_italic_underscores(self):
        self.assertEqual(convert("_Hello 123_"), "𝘏𝘦𝘭𝘭𝘰 123")

    def test_bold_italic_asterisks(self):
        self.assertEqual(convert("***Hello World***"), "𝙃𝙚𝙡𝙡𝙤 𝙒𝙤𝙧𝙡𝙙")

    def test_bold_italic_underscores(self):
        self.assertEqual(convert("___Hello World___"), "𝙃𝙚𝙡𝙡𝙤 𝙒𝙤𝙧𝙡𝙙")

    def test_monospace(self):
        self.assertEqual(convert("`Hello 123`"), "𝙷𝚎𝚕𝚕𝚘 𝟷𝟸𝟹")

    def test_strikethrough(self):
        self.assertEqual(convert("~~Hello~~"), "H̶e̶l̶l̶o̶")

    def test_preserves_punctuation_emoji_and_line_breaks(self):
        self.assertEqual(convert("**Hi, Jana!**\n🙂"), "𝗛𝗶, 𝗝𝗮𝗻𝗮!\n🙂")

    def test_markdown_inside_inline_code_is_monospace_not_parsed(self):
        self.assertEqual(convert("`**Hello**`"), "**𝙷𝚎𝚕𝚕𝚘**")

    def test_nested_styles_convert_inner_first_then_outer_available_chars(self):
        self.assertEqual(convert("**Hello *World***"), "𝗛𝗲𝗹𝗹𝗼 𝘞𝘰𝘳𝘭𝘥")

    def test_overlapping_or_unmatched_markers_are_left_safe(self):
        self.assertEqual(convert("**Hello *World**"), "𝗛𝗲𝗹𝗹𝗼 *𝗪𝗼𝗿𝗹𝗱")
        self.assertEqual(convert("Before **Hello"), "Before **Hello")

    def test_unsupported_characters_remain_unchanged(self):
        self.assertEqual(convert("**Ångström café №1**"), "Å𝗻𝗴𝘀𝘁𝗿ö𝗺 𝗰𝗮𝗳é №𝟭")

    def test_non_string_raises_conversion_error(self):
        with self.assertRaises(ConversionError):
            convert(None)  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
