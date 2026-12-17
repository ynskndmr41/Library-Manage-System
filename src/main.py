from file_manager import FileManager
from library_service import LibraryService
from menu_controller import MenuController

if __name__ == "__main__":
    fm = FileManager()
    service = LibraryService(fm)
    MenuController(service).run()
