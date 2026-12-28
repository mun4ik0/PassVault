from exceptions import AlreadyInDb, NonExistentEntry
class Database:
    def __init__(self):
        self.database : dict[str, dict[str, str]] = {}


    def add_data(
            self,
            title : str,
            username : str,
            password : str
    ) -> None:
        if not self.exists(title, username):
            if title not in self.database:
                self.database[title] = {}
            self.database[title][username] = password
        else:
            raise AlreadyInDb("Such a record already exists in the database")

    def delete_data(
            self,
            title : str,
            username : str
    ) -> None:
        if self.exists(title, username):
            del self.database[title][username]
            if not self.database[title]:
                self.database.pop(title)
        else:
            raise NonExistentEntry("This entry does not exist")


    def search_data(
            self,
            user_input : str
    ) -> dict[str,dict[str,str]]:
        query = user_input
        if not query:
            raise NonExistentEntry("This entry does not exists")
        result : dict[str,dict[str,str]] = {}
        for title, data in self.database.items():
            for username_key, password_val in data.items():
                username = username_key
                password = password_val

                if query in username or query in title:
                    result.setdefault(title, {})[username] = password

        return result

    def change_data(
            self,
            title : str,
            username : str,
            new_data : str
    ) -> None:
        if title in self.database:
            if username in self.database[title]:
                self.database[title][username] = new_data
            else:
                raise NonExistentEntry("This entry does not exist")
        else:
            raise NonExistentEntry("This entry does not exist")


    def exists(
            self,
            title : str,
            username : str
    ) -> bool:
        if title in self.database:
            if username in self.database[title]:
                return True
        return False

