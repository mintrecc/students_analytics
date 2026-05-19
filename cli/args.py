import argparse


def get_args():
    parser = argparse.ArgumentParser(description='Successful analysis')

    parser.add_argument('--file', type=str, default='data/grades.csv', help='File path')
    parser.add_argument('--group', type=str, help='Group filter')
    parser.add_argument('--export', type=str, help='Save dict results on JSON')

    args = parser.parse_args()
    return args