package io.libdmmy.huk;

import android.app.Activity;
import android.os.Bundle;
import android.view.Gravity;
import android.view.KeyEvent;
import android.view.WindowManager.LayoutParams;
import android.view.inputmethod.EditorInfo;
import android.widget.EditText;
import android.widget.TextView;
import android.widget.TextView.OnEditorActionListener;
import android.widget.Toast;

public class AssistantActivity extends Activity {
	AssistantActivity me;
	EditText mPrompt;
	
	@Override
	protected void onCreate(Bundle savedInstanceState) {
		me = this;
		
		super.onCreate(savedInstanceState);
		
		setFinishOnTouchOutside(false);
		setShowWhenLocked(true);
		getWindow().clearFlags(LayoutParams.FLAG_DIM_BEHIND);
		getWindow().setGravity(Gravity.BOTTOM);
		
		setContentView(R.layout.activity_assistant);
		
		this.mPrompt = findViewById(R.id.prompt);
		this.mPrompt.setOnEditorActionListener(new OnEditorActionListener() {
			@Override
			public boolean onEditorAction(TextView tv, int arg1, KeyEvent arg2) {
				if (arg1 == EditorInfo.IME_ACTION_DONE) {
					Toast.makeText(me, tv.getText(), Toast.LENGTH_LONG).show();
					finish();
					return true;
				}
				return false;
			}
		});
	}
	
	@Override
	protected void onStart() {
		super.onStart();
		
		this.mPrompt.requestFocus();
	}
}
