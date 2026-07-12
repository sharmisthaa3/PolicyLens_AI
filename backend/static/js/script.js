// ===============================================
// PolicyLens AI
// Global JavaScript
// ===============================================

// Navbar shadow on scroll

window.addEventListener("scroll", () => {

    const navbar = document.querySelector(".navbar");

    if (!navbar) return;

    if (window.scrollY > 20) {

        navbar.style.boxShadow =
            "0 12px 30px rgba(0,0,0,0.35)";

    }

    else {

        navbar.style.boxShadow = "none";

    }

});



// Smooth scrolling

document.querySelectorAll('a[href^="#"]').forEach(anchor => {

    anchor.addEventListener("click", function(e){

        e.preventDefault();

        const target=document.querySelector(
            this.getAttribute("href")
        );

        if(target){

            target.scrollIntoView({

                behavior:"smooth"

            });

        }

    });

});



// Fade animation

const observer = new IntersectionObserver(entries=>{

entries.forEach(entry=>{

if(entry.isIntersecting){

entry.target.classList.add("show");

}

});

},{threshold:.15});

document.querySelectorAll(".fade").forEach(el=>{

observer.observe(el);

});



// Counter Animation

document.querySelectorAll(".counter").forEach(counter=>{

const target=parseInt(counter.innerText);

let current=0;

const speed=25;

const update=()=>{

if(current<target){

current+=Math.ceil(target/50);

counter.innerText=current;

setTimeout(update,speed);

}

else{

counter.innerText=target;

}

};

update();

});



// File Upload Preview

const fileInput=document.getElementById("files");

if(fileInput){

fileInput.addEventListener("change",()=>{

const preview=document.getElementById("selectedFiles");

if(!preview)return;

preview.innerHTML="";

Array.from(fileInput.files).forEach(file=>{

const li=document.createElement("li");

li.innerHTML=`📄 ${file.name}`;

preview.appendChild(li);

});

});

}



// Loading Spinner

const uploadForm=document.getElementById("uploadForm");

if(uploadForm){

uploadForm.addEventListener("submit",()=>{

const loader=document.getElementById("loader");

if(loader){

loader.style.display="flex";

}

});

}
const slides = document.querySelectorAll(".slide");

if(slides.length){

let current = 0;

setInterval(()=>{

slides[current].classList.remove("active");

current = (current + 1) % slides.length;

slides[current].classList.add("active");

},3000);

}