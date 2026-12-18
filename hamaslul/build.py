import sys
s=open('src.html').read()
assert s.count('const STUDENT=false;')==1
open('out_teacher.html','w').write(s)
t=s.replace('const STUDENT=false;','const STUDENT=true;').replace('<title>המסלול שלי</title>','<title>המסלול שלי - התנסות</title>')
open('out_student.html','w').write(t)
