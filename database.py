from exceptions import AlreadyInDb, NonExistentEntry, EmptyInput

class Database:
    def __init__(self):
        self.data : dict[str, dict[str, str]] = {}

    def exists(
            self,
            title : str,
            username : str
    ) -> bool:
        return title in self.data and username in self.data[title]

    def add_data(
            self,
            title : str,
            username : str,
            password : str
    ) -> None:
        if not title or not username or not password:
            raise EmptyInput

        elif not self.exists(title, username):
            if title not in self.data:
                self.data[title] = {}
            self.data[title][username] = password
        else:
            raise AlreadyInDb

    def delete_data(
            self,
            title : str,
            username : str
    ) -> None:
        if not title or not username:
            raise EmptyInput
        elif self.exists(title, username):
            del self.data[title][username]
            if not self.data[title]:
                self.data.pop(title)
        else:
            raise NonExistentEntry


    def search_data(
            self,
            user_input : str
    ) -> dict[str,dict[str,str]]:
        if not user_input:
            return {}
        result : dict[str,dict[str,str]] = {}
        for title, data in self.data.items():
            for username_key, password_val in data.items():
                username = username_key
                password = password_val

                if user_input.lower() in title.lower():
                    result.setdefault(title, {})[username] = password

        return result

    def change_data(
            self,
            title : str,
            username : str,
            new_data : str
    ) -> None:
        if not title or not username or not new_data:
            raise EmptyInput
        elif self.exists(title, username):
            self.data[title][username] = new_data
        else:
            raise NonExistentEntry