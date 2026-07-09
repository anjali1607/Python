
# 20 Production‑Grade SQL Date Operations

# | # | Operation | Example (PostgreSQL syntax, adaptable to MySQL/Oracle/SQL Server) | Notes |
# |---|-----------|---------------------------------|-------|
# | 1 | Current date | `SELECT CURRENT_DATE;` | ANSI standard, portable |
# | 2 | Current timestamp | `SELECT CURRENT_TIMESTAMP;` | Includes timezone awareness |
# | 3 | Extract year | `SELECT EXTRACT(YEAR FROM order_date);` | Works across DBs |
# | 4 | Extract month | `SELECT EXTRACT(MONTH FROM order_date);` | Useful for grouping |
# | 5 | Extract day | `SELECT EXTRACT(DAY FROM order_date);` | |
# | 6 | Add days | `SELECT order_date + INTERVAL '7 days';` | Safe for leap years |
# | 7 | Subtract days | `SELECT order_date - INTERVAL '30 days';` | |
# | 8 | Date difference | `SELECT AGE(end_date, start_date);` | Returns interval |
# | 9 | Days between | `SELECT DATE_PART('day', end_date - start_date);` | Numeric difference |
# | 10 | First day of month | `DATE_TRUNC('month', order_date);` | Standardized |
# | 11 | Last day of month | `DATE_TRUNC('month', order_date) + INTERVAL '1 month - 1 day';` | |
# | 12 | Week number | `EXTRACT(WEEK FROM order_date);` | ISO week support |
# | 13 | Day of week | `EXTRACT(DOW FROM order_date);` | 0=Sunday |
# | 14 | Next Monday | `order_date + ((8 - EXTRACT(DOW FROM order_date)) % 7) * INTERVAL '1 day';` | Production‑safe |
# | 15 | Quarter | `EXTRACT(QUARTER FROM order_date);` | |
# | 16 | Fiscal year start | `CASE WHEN EXTRACT(MONTH FROM order_date) >= 4 THEN EXTRACT(YEAR FROM order_date) ELSE EXTRACT(YEAR FROM order_date)-1 END;` | April fiscal year |
# | 17 | Round to nearest hour | `DATE_TRUNC('hour', order_ts);` | |
# | 18 | Convert string to date | `TO_DATE('2026-01-24','YYYY-MM-DD');` | |
# | 19 | Convert string to timestamp | `TO_TIMESTAMP('2026-01-24 16:30','YYYY-MM-DD HH24:MI');` | |
# | 20 | Timezone conversion | `order_ts AT TIME ZONE 'UTC';` | Critical in prod |


# 🐍 20 Production‑Grade Python Date Operations
from datetime import datetime, date, timedelta
import pytz
import calendar

# 1. Current date
today = date.today()
print(today)

# 2. Current timestamp
now = datetime.now()
# print(now)

# 3. Parse string to date
dt = datetime.strptime("2026-01-24", "%Y-%m-%d")
print(dt)

dt1 = datetime.strptime("26-01-24", "%y-%m-%d")
print(dt)

dt2 = datetime.strptime("2026-01-24", "%Y-%m-%d")
print(dt2)

dt = datetime.strptime("2026-01-24", "%Y-%m-%d")
print(dt)

# 4. Format date to string
formatted = dt.strftime("%d-%b-%Y")
print(formatted)

# 5. Add days
future = today + timedelta(days=7)

# 6. Subtract days
past = today - timedelta(days=30)

# 7. Difference in days
diff_days = (future - past).days

# 8. First day of month
first_day = today.replace(day=1)

# 9. Last day of month
last_day = date(today.year, today.month, calendar.monthrange(today.year, today.month)[1])

# 10. Weekday (0=Monday)
weekday = today.weekday()

# 11. ISO week number
week_num = today.isocalendar()[1]

# 12. Next Monday
days_ahead = (0 - today.weekday() + 7) % 7
next_monday = today + timedelta(days=days_ahead)

# 13. Quarter
quarter = (today.month - 1)//3 + 1

# 14. Fiscal year start (April)
fiscal_year = today.year if today.month >= 4 else today.year - 1

# 15. Round down to hour
rounded_hour = now.replace(minute=0, second=0, microsecond=0)

# 16. Convert UTC to IST
utc_now = datetime.now(pytz.utc)
ist_now = utc_now.astimezone(pytz.timezone("Asia/Kolkata"))

# 17. Days in month
days_in_month = calendar.monthrange(today.year, today.month)[1]

# 18. Leap year check
is_leap = calendar.isleap(today.year)

# 19. Age calculation
dob = date(1995, 5, 10)
age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))

# 20. Timestamp to epoch
epoch = int(now.timestamp())