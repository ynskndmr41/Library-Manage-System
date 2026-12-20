from file_manager import FileManager
from library_service import LibraryService
from menu_controller import MenuController


def main():
    fm = FileManager()
    fm.ensure_files()
    service = LibraryService(fm)
    MenuController(service).run()


if __name__ == "__main__":
    main()