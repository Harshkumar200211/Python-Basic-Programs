# 144_Local_Global_Scope
value=100
def show_scope():
    value=20
    print('Local value:',value)
show_scope()
print('Global value:',value)
