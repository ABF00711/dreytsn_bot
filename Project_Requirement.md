This is a bot for dreytsn.com.
This is a game to get top ranking by passing the most challenges.
The challenge is simple: there are continuously passing cards that are from A to K. If before card number + current card number == 13, should click current card number. If miss or click wrong card, lose. The game logs the highest passed cards counts.
So this project should do that kinds of work.
Should capture each card number: just before number and current number, and sum them, if the result is 13 click current card, if not pass and only remember for the next card.

For that, I think there need only 3 variables: before_number, current_number:

while(1) {
    current_number = capture();

    if before_number + current_number == 13
        click();
    before_number = current_number;

    if stop(){
        break;
    }

    next();
}

The above one is just algorithm. Maybe it might be wrong or not.
So if after run project, if press start btn or any special keyboard, it starts capturing. And if click Exit btn or any special keyboard, it stops.