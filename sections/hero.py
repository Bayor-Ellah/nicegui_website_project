from nicegui import ui




ui.add_head_html('''
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/7.0.1/css/all.min.css" integrity="sha512-2SwdPD6INVrV/lHTZbO2nodKhrnDdJK9/kg2XD1r9uGqPo1cUbujc+IYdlYdEErWNu69gVcYgdxlmVmzTWnetw==" crossorigin="anonymous" referrerpolicy="no-referrer" />
''')

def render():
   #big container
   with ui.element("div").style("background-image: url(/assets/picture.jpg)").classes("h-screen w-screen flex flex-col bg-cover bg-center justify-center items-center"):
      #navbar
      with ui.element("nav").classes("flex flex-row justify-between text-center items-center w-screen fixed left-0 top-0 px-20 py-10"):
         #logo
         ui.label("LOGO").classes("text-white font-bold text 2xl")

         #navlinks
         navlinks = [
            {"title": "Home", "path": "/"},
            {"title": "Menu", "path": "/"},
            {"title": "Reservation", "path": "/"},
            { "title": "Gallery", "path": "/"},
            {"title": "About", "path": "/"},
            {"title": "Blog", "path": "/"},
            {"title": "Contact", "path": "/"}
            ]
        
        
         with ui.row():
            for item in navlinks:
               ui.link(item["title"], item["path"]).classes("no-underline uppercase text-white font-bold")
            

            

            with ui.row().classes("text-white"):
               ui.html('<i class="fa-brands fa-facebook-f"></i>')
               ui.html('<i class="fa-brands fa-square-instagram"></i>')
               ui.html('<i class="fa-brands fa-x-twitter"></i>')

           

      with ui.element("div").classes("text-white font-bold text-center bg-black/50 h-full  w-full flex flex-col items-center justify-center "):
         ui.label("Welcome To").classes("text-4xl")
         ui.html("<h1>Bloom kitchen</h1>").classes("text-7xl")
         ui.button ("View Menu", color="yellow-800").classes("jusify center")

     
            
           




            

          
           
         
        


         

    
        