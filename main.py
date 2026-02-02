from typing import Dict, List

import owlready2 as ow2


class MusicRecommender:
	def __init__(self):
		self.onto = ow2.get_ontology('music.owl')
		self.onto.load()

		self.tracks = list(self.onto.Трек.instances())

	def get_track_info(self, track) -> Dict:
		info = {
			'название': track.name,
			'исполнитель': self._get_property(track, 'исполняется'),
			'жанр': self._get_property(track, 'имеетЖанр'),
			'год': self._get_property(track, 'выпущенВ'),
			'тема': self._get_property(track, 'имеетТему'),
			'альбом': self._get_property(track, 'содержитсяВ')
		}

		return info

	def _get_property(self, track, prop_name):
		prop = getattr(track, prop_name)
		if not prop:
			return None
		value = prop[0]
		return value.name if hasattr(value, 'name') else value

	def recommended_by_artist(self, artist_name: str, limit: int = 10) -> List[Dict]:
		recommended_tracks = []
		for track in self.tracks:
			if self._get_property(track, 'исполняется') == artist_name:
				recommended_tracks.append(self.get_track_info(track))
		return recommended_tracks[:limit]

	def recommended_by_genre(self, genre_name: str, limit: int = 10) -> List[Dict]:
		recommended_tracks = []
		for track in self.tracks:
			if self._get_property(track, 'имеетЖанр') == genre_name:
				recommended_tracks.append(self.get_track_info(track))
		return recommended_tracks[:limit]

	def recommended_by_year(self, year: str, limit: int = 10) -> List[Dict]:
		recommended_tracks = []
		for track in self.tracks:
			if self._get_property(track, 'выпущенВ') == year:
				recommended_tracks.append(self.get_track_info(track))
		return recommended_tracks[:limit]

	def recommended_by_theme(self, theme: str, limit: int = 10) -> List[Dict]:
		recommended_tracks = []
		for track in self.tracks:
			if self._get_property(track, 'имеетТему') == theme:
				recommended_tracks.append(self.get_track_info(track))
		return recommended_tracks[:limit]

	def recommended_by_album(self, album: str, limit: int = 10) -> List[Dict]:
		recommended_tracks = []
		for track in self.tracks:
			if self._get_property(track, 'содержитсяВ') == album:
				recommended_tracks.append(self.get_track_info(track))
		return recommended_tracks[:limit]

	def recommended_by_multiple(self, artist: str = None, genre: str = None,
	                            year: str = None, theme: str = None,
	                            album: str = None, limit: int = 10) -> List[Dict]:
		recommended_tracks = []
		for track in self.tracks:
			match = True

			if artist and self._get_property(track, 'исполняется') != artist:
				match = False
			if genre and self._get_property(track, 'имеетЖанр') != genre:
				match = False
			if year and self._get_property(track, 'выпущенВ') != year:
				match = False
			if theme and self._get_property(track, 'имеетТему') != theme:
				match = False
			if album and self._get_property(track, 'содержитсяВ') != album:
				match = False

			if match:
				recommended_tracks.append(self.get_track_info(track))

		return recommended_tracks[:limit]

	def print_recommendations(self, recommendations: List[Dict], title: str):
		print(f"\n{'='*60}")
		print(f"{title}")
		print(f"{'='*60}")

		if not recommendations:
			print("Треки не найдены\n")
			return

		for i, track in enumerate(recommendations, 1):
			print(f"\n{i}. {track['название']}")
			print(f"   Исполнитель: {track['исполнитель']}")
			print(f"   Жанр: {track['жанр']}")
			print(f"   Год: {track['год']}")
			print(f"   Тема: {track['тема']}")
			if track.get('альбом'):
				print(f"   Альбом: {track['альбом']}")
			print()

def interactive_mode(recommender: MusicRecommender):
    while True:
        print("1. Рекомендации по исполнителю")
        print("2. Рекомендации по жанру")
        print("3. Рекомендации по году")
        print("4. Рекомендации по теме")
        print("5. Рекомендации по альбому")
        print("6. Смешанный поиск (по нескольким параметрам)")
        print("0. Выход")

        choice = input("\nВыберите опцию: ").strip()

        if choice == "0":
            break
        elif choice == "1":
            artist = input("Введите имя исполнителя: ").strip()
            results = recommender.recommended_by_artist(artist)
            recommender.print_recommendations(results, f"Рекомендации по исполнителю: {artist}")
        elif choice == "2":
            genre = input("Введите жанр: ").strip()
            results = recommender.recommended_by_genre(genre)
            recommender.print_recommendations(results, f"Рекомендации по жанру: {genre}")
        elif choice == "3":
            year = input("Введите год: ").strip()
            results = recommender.recommended_by_year(year)
            recommender.print_recommendations(results, f"Рекомендации по году: {year}")
        elif choice == "4":
            theme = input("Введите тему: ").strip()
            results = recommender.recommended_by_theme(theme)
            recommender.print_recommendations(results, f"Рекомендации по теме: {theme}")
        elif choice == "5":
            album = input("Введите название альбома: ").strip()
            results = recommender.recommended_by_album(album)
            recommender.print_recommendations(results, f"Рекомендации по альбому: {album}")
        elif choice == "6":
            print("\nВведите параметры поиска (оставьте пустым для пропуска):")
            artist = input("Исполнитель: ").strip() or None
            genre = input("Жанр: ").strip() or None
            year = input("Год: ").strip() or None
            theme = input("Тема: ").strip() or None
            album = input("Альбом: ").strip() or None

            params = []
            if artist: params.append(f"Исполнитель: {artist}")
            if genre: params.append(f"Жанр: {genre}")
            if year: params.append(f"Год: {year}")
            if theme: params.append(f"Тема: {theme}")
            if album: params.append(f"Альбом: {album}")

            title = "Смешанный поиск: " + ", ".join(params) if params else "Смешанный поиск (все треки)"
            results = recommender.recommended_by_multiple(artist, genre, year, theme, album)
            recommender.print_recommendations(results, title)

if __name__ == '__main__':
	music_recommender = MusicRecommender()
	interactive_mode(music_recommender)
