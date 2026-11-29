import sys
sys.path.insert(0, 'src')
from app import app

client = app.test_client()
routes = ['/', '/research', '/visuals', '/bmc', '/curriculum', '/simulation', '/results',
          '/simulation?preset=preset_1&step=1',
          '/simulation?preset=preset_3&scenario=EE_S06&step=3']

all_ok = True
for route in routes:
    r = client.get(route)
    ok = r.status_code == 200
    all_ok = all_ok and ok
    status = "OK" if ok else "FAIL"
    print(f"  {status}  {r.status_code}  {route}")

print()
print("All OK:", all_ok)
