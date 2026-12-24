set -e
cd /home/claude/v14
python3 dump2.py > /tmp/d.txt; python3 opts.py; python3 chk.py; python3 put.py; python3 vsw.py; python3 vfix.py; python3 mkxy.py; python3 qbn.py ../app w
python3 vbi.py
for f in ../app/*.js ../app/qb/*.js ../app/vb/*.js; do node --check $f || echo BAD $f; done
