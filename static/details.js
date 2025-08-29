

function openDetails(id){
     window.location.href = "/details?"+ "id=" + id ;
}
/* function showSection(){
      const params = new URLSearchParams(window.location.search);
      const section = params.get("section");

      let allSections = document.querySelectorAll(".details");
      allSections.forEach(sec=>sec.style.display ='none');

      if(section){
           let element=document.getElementById(section);
           if(element){
                element.style.display='block';
           }
      }
} */

function goBack(){
      window.history.back();
}

if(window.location.pathname.includes('/details')){
      showSection();
}
function redirectToanotherpage(tender_id){
      window.location.href='/bidding?id='+tender_id;
}

