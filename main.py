import argparse


def main():
    print("Welcome to the TMDB CLI application!")

parser=argparse.ArgumentParser(description="TMDB CLI Tool")
parser.add_argument('--type',choices= ['popular', 'top', 'playing', 'upcoming' ], required=True, help="Type of movies to display")
args = parser.parse_args()

print(f"Movie choosed : {args.type}")

def popular_movies:

def top_rated_movies:

def upcoming_movies:

def now_playing_movies:


if __name__ == "__main__":
    main()