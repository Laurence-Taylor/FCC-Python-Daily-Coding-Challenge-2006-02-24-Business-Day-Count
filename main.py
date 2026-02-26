# import datetime to work with dates
import datetime

def count_business_days(start, end):
    count = 0
    # format start to date and assing to current_date
    actual_date = datetime.date(int(start[:4]), int(start[5:7]), int(start[8:]))
    # format end to date and assign to end_date
    end_date = datetime.date(int(end[:4]), int(end[5:7]), int(end[8:]))
    # while not pass the last date
    while actual_date <= end_date:
        # Monday is 0 and Sunday is 6
        if 0 <= actual_date.weekday() <= 4:
            count += 1 
        # add another day to current day
        actual_date += datetime.timedelta(days=1)
    return count

if __name__ == '__main__':
    print(count_business_days("2026-02-24", "2026-02-26"))
    print('--------')
    print(count_business_days("2026-02-24", "2026-02-28"))
    print('--------')
    print(count_business_days("2026-02-21", "2026-03-01"))
    print('--------')
    print(count_business_days("2026-03-08", "2026-03-17"))
    print('--------')
    print(count_business_days("2026-02-24", "2027-02-24"))
    print('--------')