import sys;sys.path.insert(0,'/home/claude/v14')
import pickle;from lib import *
Q=pickle.load(open('/tmp/Q.pkl','rb'));Q={int(k):v for k,v in Q.items()}
from last import last;last(Q);saveq(Q)
