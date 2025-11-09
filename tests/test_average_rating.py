import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))


from ratings.reports.average_rating import AverageRatingReport
from ratings.io import read_products


def make_csv(path, rows):
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write('name,brand,price,rating\n')
        for r in rows:
            f.write(','.join(map(str, r)) + '\n')


def test_average_rating_basic(tmp_path):
    p1 = tmp_path / 'a.csv'
    p2 = tmp_path / 'b.csv'
    make_csv(p1, [
        ('iphone','apple',999,4.9),
        ('galaxy','samsung',1199,4.5),
    ])
    make_csv(p2, [
        ('redmi','xiaomi',199,4.5),
        ('iphone 14','apple',799,4.2),
    ])
    products = read_products([str(p1), str(p2)])
    headers, rows = AverageRatingReport().build(products)
    assert headers == ('brand', 'rating')

    assert rows[0][0] == 'apple'
    assert rows[0][1] == '4.55'
    assert rows[1][0] == 'samsung'
    assert rows[2][0] == 'xiaomi'


def test_cli_end_to_end(tmp_path, capsys):
    from ratings.cli import main
    p = tmp_path / 'data.csv'
    make_csv(p, [
        ('iphone','Apple',999,4.9),
        ('iphone 14','apple',799,4.1),
    ])
    rc = main(['--files', str(p), '--report', 'average-rating'])
    assert rc == 0
    out = capsys.readouterr().out
    assert 'brand' in out and 'rating' in out
    assert 'Apple' in out or 'apple' in out
    assert '4.50' in out
