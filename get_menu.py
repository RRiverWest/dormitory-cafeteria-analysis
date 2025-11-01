import pdfplumber
import pickle

timeline_index = [[2, 7, 11], ["morning", "lunch", "dinner"]]


def alalysis_pdf(pdf_file_path, pickle_file_path):
    with pdfplumber.open(pdf_file_path) as pdf:
        pdf_list = list()
        for page in pdf.pages:
            pdf_list.append(page.extract_table())
        # print(pdf_list)
        with open(pickle_file_path, "wb") as f:
            pickle.dump(pdf_list, f)


def get_menu_from_date(month, day, timeline, pickle_file_path):
    with open(pickle_file_path, "rb") as f:
        menu_list = pickle.load(f)
        # 出力ファイルを開く
        # with open(first_page_file_name, "w") as text_file:
        for page in menu_list:
            # table = page.extract_tables
            for index, item in enumerate(page[0]):
                if f"{month}月{day}日" in item:
                    print(
                        f"{month}/{day}/{timeline_index[1][int(timeline)]}\n")
                    print(page[timeline_index[0][int(timeline)]][index])
                    return
