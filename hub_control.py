from pybricks.tools import hub_menu

# Make a menu to choose a letter. You can also use numbers.
selected = hub_menu("0","1", "2", "3", "4")

# Based on the selection, run a program.
if selected == "0":
    import hub_initialize
elif selected == "1":
    import REAL_Mission2
elif selected == "2":
    import M12_salvage_yay   
elif selected == "3":
    import North_West_section
elif selected == "4":
    import journey_JCB_001