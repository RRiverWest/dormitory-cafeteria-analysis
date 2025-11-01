import get_menu

pdf_file = "./menu11.pdf"
pickle_file = "./thisMonthPickle.pickle"

target_month = input("month :")
target_day = input("day :")
target_time = input("morning = 0 \nlunch   = 1 \ndinner = 2 \ntime :")
print("\n")

get_menu.alalysis_pdf(pdf_file, pickle_file)
get_menu.get_menu_from_date(target_month, target_day, target_time, pickle_file)
