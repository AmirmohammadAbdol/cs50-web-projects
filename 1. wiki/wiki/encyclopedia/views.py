from django.shortcuts import render, redirect
from . import util
import markdown2
from random import choice

def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries(),
        "title" : "Encyclopedia",
    })

def mk_to_html(title):
    if title not in list(map(lambda x: x.lower(), util.list_entries())):
        return None
    markdown_content = util.get_entry(title)
    return markdown2.markdown(markdown_content)

def entry(request, title):
    title_lower = title.lower()
    if title != title_lower:
        return redirect('entry', title=title_lower)
    list_entries = util.list_entries()
    for item in list_entries:
        if item.lower() == title:
            html_content = mk_to_html(title)
            return render(request, "encyclopedia/entry.html", {
                "title": item,
                "html_content": html_content,
            })
    return render(request, "encyclopedia/notfound.html")

def search(request):
    lst = util.list_entries()
    entries = list(map(lambda x: x.lower(), util.list_entries()))
    entries_ = []
    if request.method == 'POST':
        entry_search = request.POST['q'].lower()
        if entry_search in entries:
            return entry(request, entry_search)
        for i in range(len(entries)):
            if entry_search in entries[i]:
                entries_.append(lst[i])
        if entries_:
            return render(request, "encyclopedia/search.html",{
                "entries": entries_,
                "title": 'Search'
            })
        return render(request, "encyclopedia/notfound.html")
    
def newpage(request):
    if request.method == "GET":
        return render(request, "encyclopedia/newpage.html")
    else:
        title = request.POST["title"]
        content = request.POST["content"]
        if title.lower() in list(map(lambda x: x.lower(), util.list_entries())):
            return render(request, "encyclopedia/exist.html", {
                "name": title,
            })
        else:
            util.save_entry(title, content)
            return redirect("entry", title=title)
        
def edit(request):
    if request.method == "POST":
        title = request.POST['title']
        content = util.get_entry(title)
        return render(request, "encyclopedia/edit.html",{
            "title": title,
            "content": content,
        })
    
def save(request):
    if request.method == "POST":
        title = request.POST['title']
        content = request.POST['content']
        util.save_entry(title, content)
        html_content = mk_to_html(title)
        return redirect("entry", title=title)
    
def random_entry(request):
    entries = util.list_entries()
    random_entry = choice(entries)
    random_entry_lower = random_entry.lower()
    html_content = mk_to_html(random_entry_lower)
    return redirect("entry", title=random_entry)