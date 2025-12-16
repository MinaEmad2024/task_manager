from flet import *  
import flet as ft
import datetime
import csv
import os 
import pprint

double_click:bool = False

def main(page: Page):

    BG = '#041955'
    FWG = '#97b4ff'
    FWG2 = '#345088'
    FG = '#3450a1'
    PINK = '#eb06ff'
    global flag
    flag = 0
    global tasks
    global categories_card
    global day
    day = datetime.datetime.today().strftime('%d-%m-%Y') #"".join(list(datetime.datetime.isoformat(datetime.datetime.today()))[:10]) #convert datetime today object to a string of today
    #print(day)
    global category_value, task_value, duration_value, outcome_value, location_value, end_date_value, task_category_value, tasks_length
    global tasks_scheduled, selected_category, cat_x, task_index_value, new_scheduled_date
    category_value = ""
    task_value = ""
    duration_value = ""
    outcome_value = ""
    location_value = ""
    end_date_value = ""
    task_category_value = ""
    

    
    file_name = 'categories.csv'
    task_file = "tasks.csv"

######## Check if the categories file and task file exist and if not create them ###############
    if not os.path.isfile(file_name):
        # Create a new CSV file and write the header
        with open(file_name, mode='w', newline='') as file:
            writer = csv.writer(file)
            # Write the header row (customize as needed)
            writer.writerow(['category_name'])
        print(f"{file_name} created successfully.")
    else:
        print(f"{file_name} already exists.")

        # Check if the categories file exists
    if not os.path.isfile(task_file):
        # Create a new CSV file and write the header
        with open(task_file, mode='w', newline='') as file:
            writer = csv.writer(file)
            # Write the header row (customize as needed)
            writer.writerow(['Index', 'Task_name', 'duration', 'outcome', 'location', 'deadline', 'task_category', 'Archived'])
        print(f"{task_file} created successfully.")
    else:
        print(f"{task_file} already exists.")
    
########### reading csv file ################################
    cat_x = []
    with open('categories.csv', 'r') as csvfile:
        # creating a csv reader object
        csvreader = csv.reader(csvfile)
        # extracting each data row one by one
        for row in csvreader:
                cat_x.append(row)
            #create_task_view.content.controls[8].controls[0].options.append(row)
        cat_xx = cat_x[1:]
        # print(cat_xx)
    task_x = []
    with open('tasks.csv', 'r') as csvfile:
        # creating a csv reader object
        csvreader = csv.reader(csvfile)
        # extracting each data row one by one
        for row in csvreader:
            task_x.append(row)
    task_xx = task_x[1:]
    tasks_length = len(task_xx)
    tasks_scheduled = [ task for task in task_xx if task[5]==day]
    tasks_unscheduled = [task for task in task_xx if task[5]==""]
    tasks_by_category = [task for task in task_xx if task[5]==category_value]
    # print(task_xx)
    # print(tasks_scheduled)
    # print(tasks_unscheduled)
    # print(tasks_by_category)


######### add data to csv files ###########################

    def add_category(category):
            
            if category_value == "":
                page.open(alert_5)
            else:
                with open('categories.csv', 'a', newline='') as csvfile:
                    # creating a csv writer object
                    csvwriter = csv.writer(csvfile)
                    csvwriter.writerows([[category]])
                page.open(alert_category_4)
                print(category)

    def add_task():
        task = [tasks_length+1, task_value, duration_value, outcome_value, location_value, end_date_value, task_category_value]
        if task_value == "" or duration_value =="" or outcome_value =="" or task_category_value =="":
            page.open(alert_5)
        else:
            with open('tasks.csv', 'a', newline='') as csvfile:
                    # creating a csv writer object
                    csvwriter = csv.writer(csvfile)
                    csvwriter.writerows([task])
            page.open(alert_4)
            print(task)

################### update and delete tasks csv ####################
    def reschedule_date(e):
        global task_index_value
        global new_scheduled_date
        new_scheduled_date = (new_date_input.value).strftime("%d-%m-%Y")
        print(new_scheduled_date)
        task_x[int(task_index_value)][5] = new_scheduled_date
        print(task_x[int(task_index_value)])
        with open('tasks.csv', 'w', newline='') as csvfile:
            # creating csv writer object
            csvwriter = csv.writer(csvfile)
            # create new contents for tasks.csv
            for task in task_x :
                csvwriter.writerow(task)
        page.close(alert_1)
        page.open(alert_3)
        page.update()


    new_date_input = DatePicker(on_change=reschedule_date, 
                            first_date=datetime.datetime(year=datetime.datetime.today().year, month=datetime.datetime.today().month, day=datetime.datetime.today().day), 
                            last_date=datetime.datetime(year=2026, month=1, day=1), )


    def update_task_date(e):
        global task_index_value
        global new_scheduled_date
        page.open(new_date_input)


    def delete_task(e):
        print(task_index_value)
        new_tasks_csv_index= 0
        pprint.pprint(task_x)
        task_x.pop(int(task_index_value))
        for task in task_x:
            task[0]= new_tasks_csv_index
            new_tasks_csv_index += 1
        pprint.pprint(task_x)
        
        with open('tasks.csv', 'w', newline='') as csvfile:
            # creating csv writer object
            csvwriter = csv.writer(csvfile)
            # create new contents for tasks.csv
            for task in task_x :
                csvwriter.writerow(task)
                # task[0] = new_tasks_csv_index
        page.open(alert_2)

        page.update()
#################### Delete a category from  categories csv ##################

    def delete_category(e):
        global selected_category
        global cat_x
        print(selected_category)
        delete = True
        for task in task_x:
            if task[6] == selected_category:
                page.open(alert_Category_3)
                delete = False

        if delete == True:
            print(cat_x)
            cat_index = 0
            for item in cat_x:
                if item[0] == selected_category:
                    print(cat_index)
                    cat_x.pop(cat_index)
                cat_index += 1
            print(cat_x)
            with open('categories.csv', 'w', newline='') as csvfile:
                # creating a csv writer object
                csvwriter = csv.writer(csvfile)
                for cat in cat_x:    ### create new contents for categories.csv
                    csvwriter.writerows([cat])
            page.open(alert_Category_2)
       
        
##################### alerts and its actions ################## 
    def handle_close_category(e):
        page.close(alert_Category_1)
        # page.add(Text(f"Modal dialog closed with action: {e.control.text}"))

    def handle_close_task(e):
        page.close(alert_1)
    
    def get_category(e):
        global selected_category
        selected_category = e.control.text
        page.open(alert_Category_1) 

    alert_Category_1 = AlertDialog(
            modal=True,
        title=Text("confirmation"),
        content=Text("Do you really want to delete category?"),
        actions=[
            TextButton("Delete", on_click=delete_category),
            TextButton("cancel", on_click=handle_close_category),
        ],
        actions_alignment=MainAxisAlignment.END,
        # on_dismiss=lambda e: page.add(
        #     Text("Modal dialog dismissed"),
        # ),)
        )
    alert_Category_2 = AlertDialog(
        title=Text("Success"),
        content=Text("You have deleted this category successfully"),
        actions_alignment=MainAxisAlignment.END,
        # on_dismiss=lambda e: page.add(
        #     Text("Modal dialog dismissed"),
        # ),)
        )
    alert_Category_3 = AlertDialog(
        title=Text("Failure"),
        content=Text("You can not deleted this category as it has tasks bound to it?"),
        actions_alignment=MainAxisAlignment.END,
        # on_dismiss=lambda e: page.add(
        #     Text("Modal dialog dismissed"),
        # ),)
        )
    alert_category_4 = AlertDialog(
        title=Text("Success"),
        content=Text("Category created successfully"),
        actions_alignment=MainAxisAlignment.END,
        # on_dismiss=lambda e: page.add(
        #     Text("Modal dialog dismissed"),
        # ),)
        )

    alert_1 = AlertDialog(
            modal=True,
        title=Text("confirmation"),
        content=Text("Do you really want to delete this task or reschedule it ?"),
        actions=[
            TextButton("Reschedule", on_click=update_task_date),
            TextButton("Delete", on_click=delete_task),
            TextButton("cancel", on_click=handle_close_task),

        ],
        actions_alignment=MainAxisAlignment.END,
        # on_dismiss=lambda e: page.add(
        #     Text("Modal dialog dismissed"),
        # ),)
        )
    alert_2 = AlertDialog(
        title=Text("Success"),
        content=Text("You have deleted this task successfully"),
        actions_alignment=MainAxisAlignment.END,
        )
    alert_3 = AlertDialog(
        title=Text("Success"),
        content=Text("You have rescheduled this task successfully"),
        actions_alignment=MainAxisAlignment.END,
        )
    alert_4 = AlertDialog(
        title=Text("Success"),
        content=Text("A new task is created successfully"),
        actions_alignment=MainAxisAlignment.END,
        #         actions=[
        #     TextButton("Reschedule", on_click=handle_close),
        #         ],
        # on_dismiss=lambda e: page.add(
        #     Text("Modal dialog dismissed"),
        # ),)
    )
    alert_5 = AlertDialog(
        title=Text("alert"),
        content=Text("Some required data are missing"),
        actions_alignment=MainAxisAlignment.END,
        #         actions=[
        #     TextButton("Reschedule", on_click=handle_close),
        #         ],
        # on_dismiss=lambda e: page.add(
        #     Text("Modal dialog dismissed"),
        # ),)
    )


##### fetching Data from textfileds & containers  ######################
    def text_field_value(e):   #### category value 
        global category_value
        category_value = e.control.value
    
    def task_field_value(e):   #### task value 
        global task_value
        task_value = e.control.value

    def duration_field_value(e):   #### duration value 
        global duration_value
        duration_value = e.control.value

    def outcome_field_value(e):   #### outcome value 
        global outcome_value
        outcome_value = e.control.value

    def location_field_value(e):   #### location value 
        global location_value
        location_value = e.control.value
    
    def category_field_value(e):
        global task_category_value 
        task_category_value = e.control.value
    
    def categories_card_value(e):
        global category_value
        category_value = e.control.text
        print(category_value)
        tasks_B.controls.clear()
        tasks_by_category_2 =[task for task in task_xx if task[6] == category_value]
        print(tasks_by_category_2)
        for i in range(len(tasks_by_category_2)):
            tasks_B.controls.append(
            Container(
                height=70,
                width=400,
                bgcolor=BG,
                border_radius=25,
                content= Row(controls=[ ElevatedButton(text=tasks_by_category_2[i][0], color='white',bgcolor=PINK, on_click=lambda e:get_task_index(e)),
                                       Text(value=tasks_by_category_2[i][1], color='white'), Text(value=tasks_by_category_2[i][2], color='white'), 
                                       Text(value=tasks_by_category_2[i][3], color='white'), Text(value=tasks_by_category_2[i][4], color='white')],
                                       alignment=MainAxisAlignment.SPACE_AROUND),
                on_click= lambda e: page.open(alert_1) 
            ),
        )
        page.update()        
  
    def get_task_index(e):
        global task_index_value
        task_index_value = e.control.text
        print(task_index_value)
        page.open(alert_1)

        
########### date picker ############################
    def date_change(e):
        global tasks_scheduled
        global day
        global end_date_value
        day = (date_input.value).strftime("%d-%m-%Y")
        #print(outer_page_contents.content.controls[4].controls[0].value)
        outer_page_contents.content.controls[4].controls[0].value = day
        create_task_view.content.controls[6].controls[0].value = day
        print((create_task_view.content.controls)[6].controls[0].value )
        tasks_scheduled = [ task for task in task_xx if task[5]==(date_input.value).strftime("%d-%m-%Y")]
        print(tasks_scheduled)
        tasks_A.controls.clear()
        for i in range(len(tasks_scheduled)):
            tasks_A.controls.append(
            Container(
                height=70,
                width=400,
                bgcolor=BG,
                border_radius=25,
                content= Row(controls=[ ElevatedButton(text=tasks_scheduled[i][0], color='white',bgcolor=PINK, on_click=lambda e:get_task_index(e)),
                                        Text(value=tasks_scheduled[i][1], color='white'), Text(value=tasks_scheduled[i][2], color='white'), 
                                        Text(value=tasks_scheduled[i][3], color='white'), Text(value=tasks_scheduled[i][4], color='white')
                                       ],
                                       alignment=MainAxisAlignment.SPACE_AROUND),
                on_click= lambda e: page.open(alert_1) 
            ),
        )
        page.update()
        end_date_value = day

    date_input = DatePicker(on_change=date_change, 
                            first_date=datetime.datetime(year=datetime.datetime.today().year, month=datetime.datetime.today().month, day=datetime.datetime.today().day), 
                            last_date=datetime.datetime(year=2026, month=1, day=1), )


######### tasks & categories populating functions #################
    tasks_A = Column(    ## scheduled tasks 
        height=300,
        scroll='auto',
    )
    for i in range(len(tasks_scheduled)):
        tasks_A.controls.append(
            Container(
                height=70,
                width=400,
                bgcolor=BG,
                border_radius=25,
                content= Row(controls=[ElevatedButton(text=tasks_scheduled[i][0], color='white',bgcolor=PINK, on_click=lambda e:get_task_index(e)),
                                       Text(value=tasks_scheduled[i][1], color='white'), Text(value=tasks_scheduled[i][2], color='white'), 
                                       Text(value=tasks_scheduled[i][3], color='white'), Text(value=tasks_scheduled[i][4], color='white')
                                       ],
                                       alignment=MainAxisAlignment.SPACE_AROUND),
                on_click= lambda e: page.open(alert_1) 
            ),
        )
    
    tasks_B = Column(    ## by category tasks 
        height=300,
        scroll='auto',
    )
    for i in range(len(tasks_by_category)):
        tasks_B.controls.append(
            Container(
                height=70,
                width=400,
                bgcolor=BG,
                border_radius=25,
                content= Row(controls=[ElevatedButton(text=tasks_by_category[i][0], color='white',bgcolor=PINK, on_click=lambda e:get_task_index(e)),
                                       Text(value=tasks_by_category[i][1], color='white'), Text(value=tasks_by_category[i][2], color='white'), 
                                       Text(value=tasks_by_category[i][3], color='white'), Text(value=tasks_by_category[i][4], color='white')],
                                       alignment=MainAxisAlignment.SPACE_AROUND),
                on_click= lambda e: page.open(alert_1) 
            ),
        )

    tasks_C = Column(    ## unscheduled tasks 
        height=500,
        scroll='auto',
    )
    for i in range(len(tasks_unscheduled)):
        tasks_C.controls.append(
            Container(
                height=70,
                width=400,
                bgcolor=BG,
                border_radius=25,
                content= Row(controls=[ElevatedButton(text=tasks_unscheduled[i][0], color='white',bgcolor=PINK, on_click=lambda e:get_task_index(e)),
                    Text(value=tasks_unscheduled[i][1], color='white'), Text(value=tasks_unscheduled[i][2], color='white'), 
                    Text(value=tasks_unscheduled[i][3], color='white'), Text(value=tasks_unscheduled[i][4], color='white')],
                                       alignment=MainAxisAlignment.SPACE_AROUND),
                on_click= lambda e: page.open(alert_1) 
            ),
        )
   
    category_list = Column(
        height=300,
        scroll='auto',
    )
    for cat in (cat_xx):
        category_list.controls.append(
            Container(
                height=70,
                width=400,
                bgcolor=BG,
                border_radius=25,
                padding=padding.only(left=20, top=25, right=20, bottom=20),
                # content=CustomCheckBox(color=PINK, size=30, label=""), 
                content= ElevatedButton(text=cat[0], color='white', on_click= lambda e: get_category(e), height=70, width=400,bgcolor=BG),
            ),
        )

    categories_card = Row(
        scroll='auto'
    )
    # categories = [1, 2, 3]
    for i,cat in enumerate(cat_xx):
        categories_card.controls.append(     
                Container(
                    bgcolor=BG, height=115, width=160,border_radius=20, padding=15,
                    content =Column(
                        controls=[
                        Text(value=i+1, color='white'),
                        ElevatedButton(text=cat[0], color='white',bgcolor=BG, on_click=categories_card_value),
                        Container(
                            width=160,
                            height=5,
                            bgcolor='white',
                            border_radius=20,
                            padding=padding.only(right=i*30),
                            content=Container(
                                bgcolor=PINK
                            ),
                        )
                    ])
                )
        )


########## animation functions #####################
    
    def shrink_2(e):
        global flag
        flag += 1 
        if flag == 1:
             restore_factor = 0.5
             size = 110
        else:
             restore_factor = 0.6
             size = 115
        page_2.controls[0].width = size
        page_2.controls[0].scale = Scale(
            restore_factor, alignment=alignment.center_right
        )
        page.update()

    def shrink_3(e):
        global flag
        flag += 1 
        if flag == 1:
             restore_factor = 0.5
             size = 110
        else:
             restore_factor = 0.6
             size = 115
        page_3.controls[0].width = size
        page_3.controls[0].scale = Scale(
            restore_factor, alignment=alignment.center_right
        )
        page.update()

    def restore_2(e):
        global flag
        flag -= 1
        page_2.controls[0].width = 400
        page_2.controls[0].scale = Scale(
            1, alignment=alignment.center_right
        )
        page.update() 

    def restore_3(e):
        global flag
        flag -= 1
        page_3.controls[0].width = 400
        page_3.controls[0].scale = Scale(
            1, alignment=alignment.center_right
        )
        page.update()    


################  Create task and category views #################
    def click(e):
        # print("Button was clicked")
        page.go("/create_task")

    create_category_view = Container(
        width=600,
        height=800,
        bgcolor=FG,
        border_radius=35,
        padding=padding.only(left=50,top=60,right=20),
        content=Column(
            controls=[  
            Container(
            height=40,
            width=40,
            on_click=click, # lambda _: page.go("/create_task")
            content=Text(value='X', color='white', size=30)
            ),
            Row(controls=[Text(value="Add Category", color='white', theme_style=TextThemeStyle.HEADLINE_MEDIUM, weight=FontWeight.BOLD)],
                alignment=MainAxisAlignment.CENTER),
            TextField(label='Write the new category name here (Required) ',text_align=TextAlign.LEFT, width=350, bgcolor='white', on_change=text_field_value),
            Row(controls=[ElevatedButton(text="Add new Category",
                                         #disabled=False, 
                                         color=PINK, 
                                         width=200,
                                         on_click= lambda e:add_category(category=category_value)
                                         )],
                alignment=MainAxisAlignment.CENTER),    
            Container(height=30),
            category_list,
            ]
        )
    )

    create_task_view = Container(
        width=600,
        height=800,
        bgcolor=FG,
        border_radius=35,
        padding=padding.only(left=30,top=35,right=50),
        content=Column(
            controls=[
                Container(
                height=40,
                width=40,
                on_click=lambda _: page.go("/"),
                content=Text(value='X', color='white', size=30)
                    ),
                Row(controls=[Text(value="Task Configurator", color='white', theme_style=TextThemeStyle.HEADLINE_MEDIUM, weight=FontWeight.BOLD)]
                    , alignment=MainAxisAlignment.CENTER),
                TextField(label='start a task with a Verb (Required) ',text_align=TextAlign.LEFT, width=300, bgcolor='white', on_change=task_field_value),
                TextField(label='duration in minutes (Required) ',text_align=TextAlign.LEFT, width=300, bgcolor='white', on_change=duration_field_value),
                TextField(label='the desired outcome (Required) ',text_align=TextAlign.LEFT, width=300, bgcolor='white', on_change=outcome_field_value),
                TextField(label='Location ( Optional ) ',text_align=TextAlign.LEFT, width=300, bgcolor='white', on_change=location_field_value),
                Row(controls=[Text(value=f'{day}',color='white', weight=FontWeight.BOLD)]
                    ,alignment=MainAxisAlignment.CENTER),
                Row(controls=[ElevatedButton(text='choose a date',on_click=lambda _:page.open(date_input))],
                    alignment=MainAxisAlignment.CENTER),
                Row(controls=[Dropdown(width=300,bgcolor='white',filled=True,fill_color='white',hint_text="Choose a category? (Required)",
                                       options=[dropdown.Option(cat[0]) for cat in cat_xx],
                                       on_change=category_field_value)],alignment=MainAxisAlignment.CENTER),
                Row(controls=[ElevatedButton(text="Add new task", color=PINK, width=200, on_click=lambda e:add_task())],
                    alignment=MainAxisAlignment.CENTER),
                Container(height=5),
                Row(controls=[
                Text(value="Add Category",color='white', weight=FontWeight.BOLD),],
                alignment=MainAxisAlignment.CENTER),
                Row(
                controls=[ElevatedButton(text='Add new Category', color=PINK, on_click=lambda _: page.go("/create_category"),)]
                    ,alignment=MainAxisAlignment.CENTER)
            ]
        )
    )


########## stack pages content ###########
    inner_page_Content = Container(
        padding=padding.only(right=100),
        content=Column(
                controls=[
                Container(
                        on_click=lambda e: restore_2(e),
                        content=Text(value="Back >>", color='white', size=20)
                                                        ),
                Row(controls=[Text(value="Unscheduled", color='white', theme_style=TextThemeStyle.HEADLINE_MEDIUM, weight=FontWeight.BOLD )],
                        alignment=MainAxisAlignment.CENTER),
                Row(controls=[Text(value="tasks", color='white', theme_style=TextThemeStyle.HEADLINE_MEDIUM, weight=FontWeight.BOLD )],
                        alignment=MainAxisAlignment.CENTER),
                Container(height=5),
                tasks_C,
                ]
        )
    )
    middle_page_Content = Container(
        padding=padding.only(right=100), #left=-50,
        content=Column(
                controls=[
                Container(
                        on_click=lambda e: restore_3(e),
                        content=Text(value="Back >>", color='white', size=20)
                    ),
                Row(controls=[Text(value="Categories", color='white', theme_style=TextThemeStyle.HEADLINE_MEDIUM, weight=FontWeight.BOLD )],
                        alignment=MainAxisAlignment.CENTER),
                Container(height=5),
                Container(
                   padding=padding.only(top=10,bottom=20),
                   content=categories_card
               ),
                Container(height=5),
                tasks_B,
                Container( 
                    on_click=lambda e: shrink_2(e),
                    content=Row(
                    alignment=MainAxisAlignment.CENTER, 
                    controls=[
                        Text(value="< Unscheduled tasks", color='white', theme_style=TextThemeStyle.HEADLINE_MEDIUM, weight=FontWeight.BOLD ),
                    ], )
                ),
            ]
        )
    )
    outer_page_contents = Container(
        content=Column(
            controls=[
            #    Container(height=50, bgcolor=Colors.WHITE),
               Row(controls=[Text(value="HITS TASK MANAGER",color= PINK, theme_style=TextThemeStyle.HEADLINE_LARGE, weight=FontWeight.BOLD,)],
                   alignment=MainAxisAlignment.CENTER,), 
               Row(controls=[Text(value="score daily hits",color= PINK, theme_style=TextThemeStyle.HEADLINE_MEDIUM, weight=FontWeight.BOLD,)],
                   alignment=MainAxisAlignment.CENTER), 

               Row(
                    controls=[
                        Container(
                            on_click=lambda e: shrink_3(e),
                            content=Icon(Icons.MENU, color= Colors.WHITE, size=35,)
                        ),
                        Text(value="Categories", color="white")
                        # Row(
                            
                        #     controls=[
                        #         Icon(Icons.SEARCH, color= Colors.WHITE,),
                        #         Icon(Icons.NOTIFICATIONS_OUTLINED, color= Colors.WHITE,)
                        #     ]
                        # )
                    ]
                ),
               Container(height=5),
            #    Container(
            #        padding=padding.only(top=10,bottom=20),
            #        content=categories_card
            #    ),
                
                # Row(
                #    controls=[ElevatedButton(
                #                 text='Pick date',
                #                 icon = Icons.CALENDAR_MONTH,
                #                 on_click=page.open(CupertinoBottomSheet(
                #                     cupertino_date_picker,
                #                     height=216,
                #                     padding=padding.only(top=6),
                #                 )
                #               )
                #             ), 
                #             Text(value="Today", color='white')
                # ]),
            #    Container(height=5),
               Row(controls=[Text(value=f'{day}'
                                  , color=PINK,weight=FontWeight.BOLD)],alignment=MainAxisAlignment.CENTER),
               Row(controls=[
               ElevatedButton(
                                text='Pick date',
                                icon = Icons.CALENDAR_MONTH,
                                on_click=lambda _: page.open(date_input)
                            )],alignment=MainAxisAlignment.CENTER),
               Stack(
                   controls=[   
                       tasks_A,
                        FloatingActionButton(bgcolor=PINK, right=20,bottom=2, icon=Icons.ADD, on_click=click),#page.go("/create_task")),
                        Container(height=100),
                   ]
               )
            ],
        ),  
    )


############### main view stack pages ##########
    page_1 = Row(alignment='end',
        controls=[
        Container(
        width=400,
        height=800,
        bgcolor=FWG2,
        animate_offset=ft.Animation(600, AnimationCurve.DECELERATE),
        animate_scale=ft.Animation(400, AnimationCurve.DECELERATE),
        border_radius=35,
        padding=padding.only(left=50,top=60,right=20),
        content=Column(
            controls=[
                inner_page_Content
            ]
        )
    )])

    page_2 = Row(alignment='end',
        controls=[
        Container(
        width=400,
        height=800,
        bgcolor=FG,
        animate_offset=ft.Animation(600, AnimationCurve.DECELERATE),
        animate_scale=ft.Animation(400, AnimationCurve.DECELERATE),
        border_radius=35,
        padding=padding.only(left=50,top=60,right=20),
        content=Column(
            controls=[
                middle_page_Content
            ]
        )
    )])
    
    page_3 = Row(
        alignment='end',
        controls=[
            # Container(height=200, bgcolor=Colors.WHITE),
            Container(
            width=400,
            height=800,
            bgcolor=FWG,
            animate_offset=ft.Animation(600, AnimationCurve.DECELERATE),
            animate_scale=ft.Animation(400, AnimationCurve.DECELERATE),
            border_radius=35,
            padding=padding.only(
                top=50,
                left=2,
                right=62,
                bottom=5
              ),
            content=Column(
                  controls=[
                      outer_page_contents
                  ]
              )
            
            )
        ]
    )


######### main view ###########
    container = Container(
        width=400,
        height=1000 , 
        bgcolor=BG,
        border_radius=35,
        content=Stack(
            controls=[
                page_1,
                page_2,
                page_3,
            ]
        )   
    )
    # page.add(container)


########## routing ##################
    pages = {

        "/":View(
            "/",
            [
                container
            ],
        ),
        "/create_task":View(
            "/create_task",
            [
                create_task_view
            ],
        ),
        "/create_category":View(
            "/create_category",
            [
                create_category_view
            ],
        ),
    }

    def route_change(e: ft.RouteChangeEvent):  # route as argument 
        page.views.clear()
        page.views.append(
            pages[page.route])
        #     View(
        #             "/",
        #             [
        #                 container
        #             ],
        #         ),
        #     )
        # if page.route == "/create_task":
        #     page.views.append(
        #         View(
        #     "/create_task",
        #             [
        #                 create_task_view
        #             ],
        #          ),
        #     )

        # if page.route == "/create_category":
        #     page.views.append(
        #         View(
        #     "/create_category",
        #             [
        #                 create_category_view
        #             ],
        #          ),
        #     )

        page.update()   

    def view_pop(view):
        page.views.pop(view)
        top_view = page.views[-1]
        page.go(top_view.route)


##################### main app #######################
    page.add(ft.SafeArea(
        container
        ))
    page.overlay.append(date_input)
    page.overlay.append(alert_1)
    page.on_route_change = route_change
    page.on_view_pop = view_pop
    page.go(page.route)
    page.padding = 0
    page.update()

app(target=main)

#flet -r main.py
#flet run main.py


"""
Index, Task_name, duration, outcome, location, deadline, task_category
1, 29, b, c, s, 29-01-2025, Family
2, 30, b, c, s, '', Family
30, 31, b, c, s, 31-01-2025, Home
4, 31, b, c, s, 31-01-2025, Home
50,a,b,c,d,31-01-2025,Family
6,a,b,c,50,31-01-2025,Family
7,a,b,c,55,31-01-2025,Family

"""
