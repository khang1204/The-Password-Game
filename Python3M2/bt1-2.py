from datetime import datetime ,timedelta
Today = datetime.now()
newyear = datetime(2026,1,1)

remaing = newyear-Today
print(f'con{remaing.days} ngay va {remaing.seconds//3600}gio den tet duong lich 2026'
      )