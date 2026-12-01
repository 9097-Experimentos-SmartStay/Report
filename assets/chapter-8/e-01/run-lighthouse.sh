#!/usr/bin/env bash
# Mobile Lighthouse runs, alternating A (original landing) and B (current landing), same machine and throttling.
set -u
OUT=$1; N=${2:-15}
cd ~/dev/upc/landing-page && npx vite build >/dev/null 2>&1
(cd ~/dev/upc/smartstay-original/web/landing-page && python3 -m http.server 8101 >/dev/null 2>&1) & PA=$!
(cd ~/dev/upc/landing-page && npx vite preview --port 8102 --strictPort >/dev/null 2>&1) & PB=$!
sleep 6
for i in $(seq 1 $N); do
  for v in A B; do
    port=$([ $v = A ] && echo 8101 || echo 8102)
    npx -y lighthouse@12 "http://localhost:$port/" --only-categories=performance --form-factor=mobile \
      --chrome-flags="--headless=new --no-sandbox" --output=json --output-path="$OUT/$v-$i.json" --quiet >/dev/null 2>&1
    echo "$v-$i done"
  done
done
kill $PA $PB 2>/dev/null; pkill -f "vite preview --port 8102" 2>/dev/null; pkill -f "http.server 8101" 2>/dev/null
echo ALL_DONE
