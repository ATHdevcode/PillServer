document.addEventListener('DOMContentLoaded', () => {
    const socket = io();

    const timehour = document.getElementById('t1');

    const timeminute = document.getElementById('t2');

    const pilltype = document.getElementById('pill');
    
    const form = document.getElementById('f');
    
    const info = document.getElementById('cont');
    

    

    form.addEventListener('submit', (e) => {
        e.preventDefault();
        const now = new Date();
        if (timehour.value && timeminute.value) {
			
			if(now.getHours() <= timehour.value)
			{
				if(now.getMinutes() < timeminute.value && now.getHours() == timehour.value)
				{
					
					const data= {hr:timehour.value, min:timeminute.value, type:pilltype.value};
					socket.emit("pilladd", data);
					
				}
				else if(now.getHours() != timehour.value)
				{
					const data= {hr:timehour.value, min:timeminute.value, type:pilltype.value};
					socket.emit("pilladd", data);
					
				}
			}
			else
			{
				
				console.log("Invalid time, you are in the future idiot!");
				}
			
			
            
        }
    });

    socket.on('pilladd', (msg) => {

        
	console.log("pill added suc");
	console.log(msg)
	
	info.replaceChildren();
	
	msg.forEach(pill =>
	{
		
		
	const label = document.createElement('p');
	
	label.classList.add('info');

	console.log(pill.type)
	
	label.innerHTML = "PILL TYPE "+pill.type+" @"+pill.hr+":"+pill.min;
	
	info.appendChild(label);
	
	
	})
	
	
	


        
    });
});
