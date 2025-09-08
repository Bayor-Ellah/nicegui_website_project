from nicegui import ui,app
from sections import hero
from sections import welcome



#expose the static folder to the nicegui server
app.add_static_files("/assets", "assets")


#importing external icons from font awesome to nicegui
ui.add_head_html('''
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/7.0.1/css/all.min.css" 
                 integrity="sha512-2SwdPD6INVrV/lHTZbO2nodKhrnDdJK9/kg2XD1r9uGqPo1cUbujc+IYdlYdEErWNu69gVcYgdxlmVmzTWnetw==" 
                 crossorigin="anonymous" referrerpolicy="no-referrer" />

<link rel="stylesheet" href="/assets/reset.css" />                 
''')

hero.render()
welcome.render()

    



ui.run()