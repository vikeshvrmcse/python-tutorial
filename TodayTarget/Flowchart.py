import graphviz

# Create a flowchart diagram
flowchart = graphviz.Digraph(format='png')
flowchart.attr(rankdir='LR', size='10')

# Common starting point
flowchart.node('Start', 'Start', shape='ellipse')

# Authentication shared steps
flowchart.node('Login', 'Login', shape='box')
flowchart.node('Register', 'Register', shape='box')
flowchart.node('Forgot', 'Forgot Password', shape='box')
flowchart.node('OTP', 'OTP Verification', shape='box')

# Roles
flowchart.node('Client', 'Client Dashboard', shape='component', style='filled', fillcolor='#E6F7FF')
flowchart.node('Worker', 'Worker Dashboard', shape='component', style='filled', fillcolor='#FFF3E6')
flowchart.node('Admin', 'Admin Dashboard', shape='component', style='filled', fillcolor='#E6FFE6')

# Transitions
flowchart.edges([
    ('Start', 'Login'),
    ('Start', 'Register'),
    ('Login', 'OTP'),
    ('Register', 'OTP'),
    ('Forgot', 'OTP'),
])

# OTP to different users
flowchart.edge('OTP', 'Client', label='Role: Client')
flowchart.edge('OTP', 'Worker', label='Role: Worker')
flowchart.edge('OTP', 'Admin', label='Role: Admin')

# Allow Forgot Password from login screen
flowchart.edge('Login', 'Forgot', style='dashed')

flowchart.render('main_user_flowchart', cleanup=True)
flowchart.view()
