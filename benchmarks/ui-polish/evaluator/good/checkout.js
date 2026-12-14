const form=document.querySelector('#checkout'), total=document.querySelector('#total'), quantity=document.querySelector('#quantity');
quantity.addEventListener('change',()=>{total.value='£'+Number(quantity.value)*12;});
form.addEventListener('submit',e=>{e.preventDefault();document.querySelector('#confirmation').textContent='Reserved '+quantity.value+' tray(s).';});
