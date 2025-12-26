
from app import get_tv_info

def test_link(link, name):
    print(f"Testing {name}: {link}")
    try:
        result = get_tv_info(link)
        print("Successfully retrieved info:")
        # Print a summary to verify fields are not empty/None where they shouldn't be
        director, cast, story, total_rating, tv_year, trailer_link, tv_genres, tv_runtime = result
        print(f"  Title/Year: {tv_year}")
        print(f"  Director: {director}")
        print(f"  Cast: {cast[:50]}...")
        print(f"  Story: {story[:50]}...")
        print(f"  Genres: {tv_genres}")
        print(f"  Result: OK")
    except Exception as e:
        print(f"  Result: FAILED - {e}")

if __name__ == "__main__":
    # Test a few known TV series
    test_link("https://www.imdb.com/title/tt0944947/", "Game of Thrones")
    test_link("https://www.imdb.com/title/tt1475582/", "Sherlock")
    test_link("https://www.imdb.com/title/tt4574334/", "Stranger Things")
