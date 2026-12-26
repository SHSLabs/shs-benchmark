from parser import parse
from analyzer import stats
from reporter import format_stats
def run(text):
    return format_stats(stats(parse(text)))
if __name__ == '__main__':
    print(run('1,2,3'))
