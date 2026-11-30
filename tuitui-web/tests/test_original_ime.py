import unittest
from tuitui_personal.backend import is_original_ime

class OriginalImeTest(unittest.TestCase):
    def test_android_component_forms(self):
        self.assertTrue(is_original_ime('com.cyxfssx.warmime/.WarmInputMethodService'))
        self.assertTrue(is_original_ime('com.cyxfssx.warmime/com.cyxfssx.warmime.WarmInputMethodService'))
        self.assertFalse(is_original_ime('com.chatmirror.warmclone2/com.cyxfssx.warmime.WarmInputMethodService'))
        self.assertFalse(is_original_ime('null'))
