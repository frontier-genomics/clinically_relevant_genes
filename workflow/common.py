

class Files:
    @staticmethod
    def diff(inputFile1: str, inputFile2: str, outputFile: str):
        with open(inputFile1) as file_1, open(inputFile2) as file_2:
            contents_1 = file_1.readlines()
            contents_2 = file_2.readlines()

        with open(outputFile, 'w', newline='') as out:
            for l in contents_1:
                if l not in contents_2:
                    out.write(l)
