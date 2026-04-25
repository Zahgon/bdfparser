# BDF (Glyph Bitmap Distribution Format) Bitmap Font File Parser in Python
# Copyright (c) 2017-2021 Tom CHEN (tomchen.org), MIT License
# https://font.tomchen.org/bdfparser_py/


import re
import io
import pathlib
import warnings
from sys import version_info as python_version


def format_warning(message, category, filename, lineno, file=None, line=None):
    pass


warnings.formatwarning = format_warning


class Font(object):
    '''
    `Font` object

    https://font.tomchen.org/bdfparser_py/font
    '''

    __PATTERN_VVECTOR_DELIMITER = re.compile(r'[,\s]+')

    __META_TITLES = [
        'glyphname',
        'codepoint',
        'bbw',
        'bbh',
        'bbxoff',
        'bbyoff',
        'swx0',
        'swy0',
        'dwx0',
        'dwy0',
        'swx1',
        'swy1',
        'dwx1',
        'dwy1',
        'vvectorx',
        'vvectory',
        'hexdata',
    ]

    __EMPTY_GLYPH = {
        'glyphname': 'empty',
        'codepoint': 8203,  # zero-width space's codepoint
        'bbw': 0,
        'bbh': 0,
        'bbxoff': 0,
        'bbyoff': 0,
        'swx0': 0,
        'swy0': 0,
        'dwx0': 0,
        'dwy0': 0,
        'swx1': 0,
        'swy1': 0,
        'dwx1': 0,
        'dwy1': 0,
        'vvectorx': 0,
        'vvectory': 0,
        'hexdata': [],
    }

    def __init__(self, *argv):
        '''
        Initialize a `Font` object. Load the BDF font file if a file path string or a file object is present.

        https://font.tomchen.org/bdfparser_py/font#font
        '''

        if python_version < (3, 7, 0):
            from collections import OrderedDict as ordered_dict
        else:
            ordered_dict = dict

        self.headers = ordered_dict()
        self.props = ordered_dict()
        self.glyphs = ordered_dict()

        self.__glyph_count_to_check = None
        self.__curline_startchar = None
        self.__curline_chars = None

        l = len(argv)
        if l == 1:
            arg = argv[0]
            if isinstance(arg, str) or isinstance(arg, pathlib.Path):
                self.load_file_path(arg)
            elif isinstance(arg, io.IOBase):
                self.load_file_obj(arg)

    def load_file_path(self, file_path):
        '''
        Load the BDF font file in the file path.

        https://font.tomchen.org/bdfparser_py/font#load_file_path
        '''
        pass

    def load_file_obj(self, file_obj):
        '''
        Load the BDF font file object.

        https://font.tomchen.org/bdfparser_py/font#load_file_obj
        '''
        pass

    def __parse_headers(self):

        pass

    def __parse_headers_after(self):
        pass

    def __parse_props(self):

        pass

    def __parse_glyph_count(self):

        pass

    def __prepare_glyphs(self):

        pass

    def __prepare_glyphs_after(self):
        pass
                # Use old style for Python 3.5 support. For 3.6+:
                # f"The glyph count next to 'CHARS' keyword is {str(self.__glyph_count_to_check)}, which does not match the actual glyph count {str(l)}"

    def length(self):
        '''
        Returns how many glyphs actually exist in the font.

        https://font.tomchen.org/bdfparser_py/font#length
        '''
        pass

    def __len__(self):
        '''
        Same as `.length()`
        '''
        return self.length()

    def itercps(self, order=1, r=None):
        '''
        Almost identical to `.iterglyphs()`, except it returns an `iterator` of glyph codepoints instead of an `iterator` of `Glyph` objects.

        https://font.tomchen.org/bdfparser_py/font#itercps
        '''
        pass

    def iterglyphs(self, order=1, r=None):
        '''
        Returns an iterator of all the glyphs (as `Glyph` objects) in the font (default) or in the specified codepoint range in the font, sorted by the specified order (or by the ascending codepoint order by default).

        https://font.tomchen.org/bdfparser_py/font#iterglyphs
        '''
        pass

    def glyphbycp(self, codepoint):
        '''
        Get a glyph (as Glyph object) by its codepoint.

        https://font.tomchen.org/bdfparser_py/font#glyphbycp
        '''
        pass

    def glyph(self, character):
        '''
        Get a glyph (as `Glyph` object) by its character.

        https://font.tomchen.org/bdfparser_py/font#glyph
        '''
        pass

    def lacksglyphs(self, string):
        '''
        Check if there is any missing glyph and gets these glyphs' character.

        https://font.tomchen.org/bdfparser_py/font#lacksglyphs
        '''
        pass

    def drawcps(self, cps, linelimit=512, mode=1, direction='lrtb', usecurrentglyphspacing=False, missing=None):
        '''
        Draw the glyphs of the specified codepoints, to a `Bitmap` object.

        https://font.tomchen.org/bdfparser_py/font#drawcps
        '''
        pass

    def draw(self, string, linelimit=512, mode=1, direction='lrtb', usecurrentglyphspacing=False, missing=None):
        '''
        Draw (render) the glyphs of the specified words / setences / paragraphs (as a `str`), to a `Bitmap` object.

        https://font.tomchen.org/bdfparser_py/font#draw
        '''
        pass

    def drawall(self, order=1, r=None, linelimit=512, mode=0, direction='lrtb', usecurrentglyphspacing=False):
        '''
        Draw all the glyphs in the font (default) or in the specified codepoint range in the font, sorted by the specified order (or by the ascending codepoint order by default), to a `Bitmap` object.

        https://font.tomchen.org/bdfparser_py/font#drawall
        '''
        pass


class Glyph(object):
    '''
    `Glyph` object

    https://font.tomchen.org/bdfparser_py/glyph
    '''

    def __init__(self, meta_dict, font):
        '''
        Initialize a `Glyph` object. Load a `dict` of meta information and the font the glyph belongs.

        https://font.tomchen.org/bdfparser_py/glyph#glyph
        '''

        self.meta = meta_dict
        self.font = font

    def __str__(self):
        '''
        Gets a human-readable (multi-line) `str` representation of the `Glyph` object.

        https://font.tomchen.org/bdfparser_py/glyph#str-and-print
        '''

        return str(self.draw())

    def __repr__(self):
        '''
        Gets a programmer-readable `str` representation of the `Glyph` object.

        https://font.tomchen.org/bdfparser_py/glyph#repr
        '''

        return 'Glyph(' + str(self.meta) + ', ' + str(self.font) + ')'

    def cp(self):
        '''
        Get the codepoint of the glyph.

        https://font.tomchen.org/bdfparser_py/glyph#cp
        '''
        pass

    def chr(self):
        '''
        Get the character of the glyph.

        https://font.tomchen.org/bdfparser_py/glyph#chr
        '''
        pass

    def draw(self, mode=0, bb=None):
        '''
        Draw the glyph to a `Bitmap` object.

        https://font.tomchen.org/bdfparser_py/glyph#draw
        '''
        pass

    def __draw_user_specified(self, fbb):
        pass

    def __draw_original(self):
        pass

    def __draw_bb(self):
        pass

    def __draw_fbb(self):
        pass

    def origin(self, mode=0, fromorigin=False, xoff=None, yoff=None):
        '''
        Get the relative position (displacement) of the origin from the left bottom corner of the bitmap drawn by the method `.draw()`, or vice versa.

        https://font.tomchen.org/bdfparser_py/glyph#origin
        '''
        pass


class Bitmap(object):
    '''
    `Bitmap` object

    https://font.tomchen.org/bdfparser_py/bitmap
    '''

    def __init__(self, bin_bitmap_list):
        '''
        Initialize a `Bitmap` object. Load binary bitmap data (`list` of `str`s).

        https://font.tomchen.org/bdfparser_py/bitmap#bitmap
        '''

        self.bindata = bin_bitmap_list

    def __str__(self):
        '''
        Gets a human-readable (multi-line) `str` representation of the `Bitmap` object.

        https://font.tomchen.org/bdfparser_py/bitmap#str-and-print
        '''

        return '\n'.join(self.bindata).replace('0', '.').replace('1', '#').replace('2', '&')

    def __repr__(self):
        '''
        Gets a programmer-readable (multi-line) `str` representation of the `Bitmap` object.

        https://font.tomchen.org/bdfparser_py/bitmap#repr
        '''

        return 'Bitmap([\'' + '\',\n        \''.join(self.bindata) + '\'])'

    def width(self):
        '''
        Get the width of the bitmap.

        https://font.tomchen.org/bdfparser_py/bitmap#width
        '''
        pass

    def height(self):
        '''
        Get the height of the bitmap.

        https://font.tomchen.org/bdfparser_py/bitmap#height
        '''
        pass

    def clone(self):
        '''
        Get a deep copy / clone of the `Bitmap` object.

        https://font.tomchen.org/bdfparser_py/bitmap#clone
        '''
        pass

    @classmethod
    def __crop_string(cls, s, start, length):
        pass

    @classmethod
    def __string_offset_concat(cls, s1, s2, offset=0):
        pass

    @classmethod
    def __listofstr_offset_concat(cls, list1, list2, offset=0):
        pass

    @classmethod
    def __crop_bitmap(cls, bitmap, w, h, xoff, yoff):
        pass

    def crop(self, w, h, xoff=0, yoff=0):
        '''
        Crop and/or extend the bitmap.

        https://font.tomchen.org/bdfparser_py/bitmap#crop
        '''
        pass

    def overlay(self, bitmap):
        '''
        Overlay another bitmap over the current one.

        https://font.tomchen.org/bdfparser_py/bitmap#overlay
        '''
        pass

    @classmethod
    def concatall(cls, bitmaplist, direction=1, align=1, offsetlist=None):
        '''
        Concatenate all `Bitmap` objects in a `list`.

        https://font.tomchen.org/bdfparser_py/bitmap#bitmapconcatall
        '''
        pass

    def __add__(self, bitmap):
        '''
        `+` is a shortcut of `Bitmap.concatall()`. Use `+` to concatenate two `Bitmap` objects and get a new `Bitmap` objects.

        https://font.tomchen.org/bdfparser_py/bitmap#-concat
        '''

        return self.__class__.concatall([self, bitmap])

    def concat(self, bitmap, direction=1, align=1, offset=0):
        '''
        Concatenate another `Bitmap` objects to the current one.

        https://font.tomchen.org/bdfparser_py/bitmap#concat
        '''
        pass

    @classmethod
    def __enlarge_bindata(cls, bindata, x=1, y=1):
        pass

    def enlarge(self, x=1, y=1):
        '''
        Enlarge a `Bitmap` object, by multiplying every pixel in x (right) direction and in y (top) direction.

        https://font.tomchen.org/bdfparser_py/bitmap#enlarge
        '''
        pass

    def __mul__(self, mul):
        '''
        `*` is a shortcut of `.enlarge()`.

        https://font.tomchen.org/bdfparser_py/bitmap#-enlarge
        '''

        if isinstance(mul, int):
            x = y = mul
        else:  # isinstance(mul, tuple)
            (x, y) = mul
        return self.__class__(self.__class__.__enlarge_bindata(self.bindata, x, y))

    def replace(self, substr, newsubstr):
        '''
        Replace a string by another in the bitmap.

        https://font.tomchen.org/bdfparser_py/bitmap#replace
        '''
        pass

    def shadow(self, xoff=1, yoff=-1):
        '''
        Add shadow to the shape in the bitmap.

        The shadow will be filled by `'2'`s.

        https://font.tomchen.org/bdfparser_py/bitmap#shadow
        '''
        pass

    def glow(self, mode=0):
        '''
        Add glow effect to the shape in the bitmap.

        The glowing area is one pixel up, right, bottom and left to the original pixels (corners will not be filled in default mode 0 but will in mode 1), and will be filled by `'2'`s.

        https://font.tomchen.org/bdfparser_py/bitmap#glow
        '''
        pass

    def bytepad(self, bits=8):
        '''
        Pad each line (row) to multiple of 8 (or other numbers) bits/pixels, with `'0'`s.

        Do this before using the bitmap for a glyph in a BDF font.

        https://font.tomchen.org/bdfparser_py/bitmap#bytepad
        '''
        pass

    def todata(self, datatype=1):
        '''
        Get the bitmap's data in the specified type and format.

        https://font.tomchen.org/bdfparser_py/bitmap#todata
        '''
        pass

    def tobytes(self, mode='RGB', bytesdict=None):
        '''
        Get the bitmap's data as `bytes` to be used with Pillow library's `Image.frombytes(mode, size, data)`.

        https://font.tomchen.org/bdfparser_py/bitmap#tobytes
        '''
        pass
