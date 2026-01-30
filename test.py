
import subprocess
import pexpect


#child = subprocess.Popen(['python3', 'moto.py'], stdin=subprocess.PIPE)
#child.communicate(b"run")

child = pexpect.spawn("python3 moto.py")
child.expect("wish:")
child.sendline("run")
