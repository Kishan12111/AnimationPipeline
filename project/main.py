from pipeline.loader import load_input
from pipeline.parser import parser
from pipeline.processor import process
from pipeline.renderer import render

images= load_input("data/Manga.zip")

for img in images:
    parsed = parser(img)
    processed = process(parsed)
    render(processed)   
    