function deleteCard(cardId){
     var card = document.getElementById(cardId);
     if(card){
         card.remove();
     }
}
function remove(id){
    window.location.href = "/delete?"+ "id=" + id ;
}