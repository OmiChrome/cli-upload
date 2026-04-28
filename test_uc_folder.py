import os
import shutil
import tempfile
from unittest.mock import MagicMock, patch

import uc

def test_process_folder():
    # Setup test folder
    tmp_dir = tempfile.mkdtemp()
    try:
        folder_path = os.path.join(tmp_dir, "test_folder")
        os.makedirs(os.path.join(folder_path, "sub1"))
        with open(os.path.join(folder_path, "file1.txt"), "w") as f:
            f.write("a")
        with open(os.path.join(folder_path, "sub1", "file2.txt"), "w") as f:
            f.write("b")

        session = MagicMock()

        with patch("uc.process_file") as mock_process_file:
            with patch("uc.Live"):
                uc.process_folder(session, folder_path, dest_folder="dest", resume=False)

            assert mock_process_file.call_count == 2

            # Extract arguments from the calls
            call_args = [call[0] for call in mock_process_file.call_args_list]

            # File 1 args: session, filepath, remote_dir, True
            file1_path = os.path.join(folder_path, "file1.txt")
            file1_remote = "dest/test_folder"

            # File 2 args: session, filepath, remote_dir, True
            file2_path = os.path.join(folder_path, "sub1", "file2.txt")
            file2_remote = "dest/test_folder/sub1"

            found_file1 = False
            found_file2 = False

            for args in call_args:
                if args[1] == file1_path:
                    assert args[2] == file1_remote
                    found_file1 = True
                elif args[1] == file2_path:
                    assert args[2] == file2_remote
                    found_file2 = True

            assert found_file1 and found_file2

    finally:
        shutil.rmtree(tmp_dir)

if __name__ == "__main__":
    test_process_folder()
    print("Test passed!")
