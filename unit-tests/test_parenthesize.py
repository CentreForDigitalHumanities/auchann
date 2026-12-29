from auchann.correct_parenthesize import correct_parenthesize


def test_parenthesize():
    data = [("n", "een", "(ee)n"),
            ("wee", "twee", "(t)wee"),
            ("gee", "geen", "gee(n)"),
            ("ga-ga-gaan", "gaan", "\u21ABga-ga\u21ABgaan"),
            ("es", "eens", "e(en)s"),
            ("feliteerd", "gefeliciteerd", "(ge)feli(ci)teerd"),
            ("feliteer", "gefeliciteerd", "(ge)feli(ci)teer(d)")]

    for original, correction, expected in data:
        actual = correct_parenthesize(original, correction)
        assert actual == expected, f"{original} \u2192 {correction}"


def test_empty_segments_are_not_repetitions():
    for original in ("-gaan", "ga--gaan", "ga-"):
        assert correct_parenthesize(original, "gaan") == f"{original} [: gaan]"


def test_repeated_segments_must_be_adjacent():
    assert correct_parenthesize("ga-g-gaan", "gaan") == "ga-g-gaan [: gaan]"
    assert correct_parenthesize("g-ga-gaan", "gaan") == "\u21ABg-ga\u21ABgaan"


def test_medial_repetition_must_recover_the_correction():
    assert correct_parenthesize("mo-or", "mr") == "m\u21ABo-o\u21ABr"
    assert correct_parenthesize("mo-or", "mor") == "m\u21ABo\u21ABor"
    assert correct_parenthesize("mo-or", "motor") == "mo-or [: motor]"


def test_longest_aligned_repetition():
    # Removing one "aa" and removing both "a"s would each yield "baat".
    assert correct_parenthesize("baa-aat", "baat") == "b\u21ABaa\u21ABaat"
